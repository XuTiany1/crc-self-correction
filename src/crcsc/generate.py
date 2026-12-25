"""vLLM generation: initial (greedy), revision (greedy, second turn), samples (n=5, T=0.7).

    python -m crcsc.generate --model llama --dataset math --stages initial,revision,samples --split dev --limit 20

Resumable: problems already in the output file are skipped. A stage won't append to a file written
with a different config hash.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import time
import zlib
from pathlib import Path

from crcsc import paths
from crcsc.checker import extract
from crcsc.data import load_rows, load_splits
from crcsc.prompts import (INITIAL_INSTRUCTION, REVISION_INSTRUCTION, initial_messages,
                           revision_messages, render_ids, template_kwargs)

STAGES = ("initial", "revision", "samples")


def sampling_config(stage: str, cfg: dict) -> dict:
    d = cfg["decoding"]
    if stage == "samples":
        return dict(n=d["n_samples"], temperature=d["sample_temperature"], top_p=d["sample_top_p"],
                    max_tokens=d["max_tokens"])
    return dict(n=1, temperature=0.0, top_p=1.0, max_tokens=d["max_tokens"], logprobs=0)


def config_hash(model_key: str, dataset: str, stage: str, cfg: dict) -> str:
    import vllm
    blob = {
        "model": cfg["models"][model_key], "revision": cfg["model_revisions"][model_key],
        "stage": stage, "dataset": dataset,
        "initial_instruction": INITIAL_INSTRUCTION,
        "revision_instruction": REVISION_INSTRUCTION if stage == "revision" else None,
        "template_kwargs": template_kwargs(model_key, cfg),
        "sampling": sampling_config(stage, cfg), "seed": cfg["seed"],
        "max_model_len": cfg["decoding"]["max_model_len"], "vllm": vllm.__version__,
    }
    return hashlib.sha256(json.dumps(blob, sort_keys=True).encode()).hexdigest()[:16]


def read_jsonl(path: Path) -> list[dict]:
    if not path.exists():
        return []
    with open(path) as f:
        return [json.loads(l) for l in f if l.strip()]


def request_seed(problem_id: str, base: int) -> int:
    """Per-request seed: sample draws don't depend on batch composition."""
    return (zlib.crc32(problem_id.encode()) + base) % (2**31 - 1)


def mean_nll(completion) -> tuple[float, float]:
    """(sum logprob over generated tokens, mean NLL). Uses per-token logprobs of chosen tokens."""
    lps = completion.logprobs
    if not lps:
        return float("nan"), float("nan")
    total = 0.0
    for tok_id, d in zip(completion.token_ids, lps):
        total += d[tok_id].logprob
    return total, -total / max(1, len(completion.token_ids))


def build_llm(model_key: str, cfg: dict):
    from vllm import LLM
    return LLM(model=cfg["models"][model_key], revision=cfg["model_revisions"][model_key],
               tokenizer_revision=cfg["model_revisions"][model_key],
               seed=cfg["seed"], generation_config="vllm",
               max_model_len=cfg["decoding"]["max_model_len"],
               gpu_memory_utilization=cfg["decoding"].get("gpu_memory_utilization", 0.9),
               enable_prefix_caching=True)


def run_stage(llm, model_key: str, dataset: str, stage: str, ids: list[str], rows: dict,
              out_path: Path, cfg: dict, chunk: int, initial_path: Path | None = None) -> None:
    from vllm import SamplingParams
    from vllm.inputs import TokensPrompt

    h = config_hash(model_key, dataset, stage, cfg)
    existing = read_jsonl(out_path)
    bad = {r["config_hash"] for r in existing} - {h}
    if bad:
        raise RuntimeError(f"{out_path} has records with config_hash {bad} != current {h}. "
                           "Refusing to mix configurations.")
    done = {r["problem_id"] for r in existing}
    todo = [i for i in ids if i not in done]
    initial = {}
    if stage == "revision":
        initial = {r["problem_id"]: r for r in read_jsonl(initial_path)}
        missing = [i for i in todo if i not in initial]
        if missing:
            raise RuntimeError(f"revision needs initial outputs; {len(missing)} missing, e.g. {missing[:3]}")
    print(f"[{model_key}/{dataset}/{stage}] hash={h} done={len(done)} todo={len(todo)}", flush=True)
    if not todo:
        return

    tok = llm.get_tokenizer()
    sc = sampling_config(stage, cfg)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    t0, n_out_tok = time.time(), 0
    for c in range(0, len(todo), chunk):
        batch = todo[c:c + chunk]
        prompts, params = [], []
        for pid in batch:
            r = rows[pid]
            msgs = (revision_messages(r["problem"], initial[pid]["text"]) if stage == "revision"
                    else initial_messages(r["problem"]))
            prompts.append(TokensPrompt(prompt_token_ids=render_ids(tok, msgs, model_key, cfg)))
            seed = request_seed(pid, cfg["seed"]) if stage == "samples" else None
            params.append(SamplingParams(**sc, seed=seed))
        outs = llm.generate(prompts, params, use_tqdm=True)
        with open(out_path, "a") as f:
            for pid, o in zip(batch, outs):
                rec = {"problem_id": pid, "model": model_key, "dataset": dataset, "stage": stage,
                       "config_hash": h, "prompt_tokens": len(o.prompt_token_ids)}
                if stage == "samples":
                    rec["samples"] = [{"text": s.text, "answer": extract(s.text, dataset, s.finish_reason),
                                       "n_tokens": len(s.token_ids), "finish_reason": s.finish_reason}
                                      for s in o.outputs]
                    n_out_tok += sum(len(s.token_ids) for s in o.outputs)
                else:
                    s = o.outputs[0]
                    lp_sum, nll = mean_nll(s)
                    rec.update(text=s.text, answer=extract(s.text, dataset, s.finish_reason), n_tokens=len(s.token_ids),
                               sum_logprob=lp_sum, mean_nll=nll,
                               cumulative_logprob=s.cumulative_logprob, finish_reason=s.finish_reason)
                    n_out_tok += len(s.token_ids)
                f.write(json.dumps(rec) + "\n")
        dt = time.time() - t0
        print(f"  {min(c + chunk, len(todo))}/{len(todo)}  {n_out_tok / dt:.0f} out tok/s", flush=True)


def select_ids(dataset: str, split: str, limit: int | None) -> list[str]:
    sp = load_splits()[dataset]
    ids = sp["dev"] + sp["pool"] if split == "all" else sp[split]
    return ids[:limit] if limit else ids


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", required=True, choices=["llama", "qwen"])
    ap.add_argument("--dataset", required=True, choices=["math", "gsm8k"])
    ap.add_argument("--stages", default="initial,revision,samples")
    ap.add_argument("--split", default="dev", choices=["dev", "pool", "all"])
    ap.add_argument("--limit", type=int, default=None)
    ap.add_argument("--chunk", type=int, default=2000)
    ap.add_argument("--gen-dir", default=None, help="override output root")
    a = ap.parse_args(argv)

    cfg = paths.CFG
    root = Path(a.gen_dir) if a.gen_dir else paths.GEN
    out = lambda st: root / a.model / a.dataset / f"{st}.jsonl"
    rows = {r["problem_id"]: r for r in load_rows(a.dataset)}
    ids = select_ids(a.dataset, a.split, a.limit)
    llm = build_llm(a.model, cfg)
    for st in a.stages.split(","):
        assert st in STAGES, st
        run_stage(llm, a.model, a.dataset, st, ids, rows, out(st), cfg, a.chunk,
                  initial_path=out("initial"))


if __name__ == "__main__":
    main()

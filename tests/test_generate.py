"""Generation code that doesn't need a GPU."""
import json
import pytest
from crcsc import paths
from crcsc.generate import config_hash, request_seed, run_stage, sampling_config
from crcsc.prompts import initial_messages, revision_messages


def test_hash_stable_and_stage_specific():
    pytest.importorskip("vllm")
    cfg = paths.CFG
    h = {st: config_hash("llama", "math", st, cfg) for st in ("initial", "revision", "samples")}
    assert len(set(h.values())) == 3
    assert h["initial"] == config_hash("llama", "math", "initial", cfg)
    assert config_hash("qwen", "math", "initial", cfg) != h["initial"]


def test_hash_changes_with_decoding():
    pytest.importorskip("vllm")
    import copy
    cfg = copy.deepcopy(paths.CFG)
    h0 = config_hash("llama", "math", "initial", cfg)
    cfg["decoding"]["max_tokens"] += 1
    assert config_hash("llama", "math", "initial", cfg) != h0


def test_request_seed_deterministic():
    assert request_seed("math/algebra/1", 0) == request_seed("math/algebra/1", 0)
    assert request_seed("math/algebra/1", 0) != request_seed("math/algebra/2", 0)


def test_sampling_configs():
    s = sampling_config("samples", paths.CFG)
    assert s["n"] == 5 and s["temperature"] == 0.7 and s["top_p"] == 1.0
    g = sampling_config("initial", paths.CFG)
    assert g["temperature"] == 0.0 and g["logprobs"] == 0


def test_revision_messages_structure():
    m = revision_messages("P", "A")
    assert [x["role"] for x in m] == ["user", "assistant", "user"]
    assert m[0] == initial_messages("P")[0]


def test_refuses_mixed_config_hash(tmp_path):
    pytest.importorskip("vllm")
    out = tmp_path / "initial.jsonl"
    out.write_text(json.dumps({"problem_id": "x", "config_hash": "deadbeef"}) + "\n")
    with pytest.raises(RuntimeError, match="config_hash"):
        run_stage(None, "llama", "math", "initial", ["x"], {}, out, paths.CFG, chunk=10)

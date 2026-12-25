"""Prompts and chat templates. Fixed before any pool data was used."""
from __future__ import annotations

INITIAL_INSTRUCTION = "Solve step by step and put the final answer in \\boxed{}."
REVISION_INSTRUCTION = ("Review your previous answer and find problems with it. Based on the "
                        "problems you found, improve your answer. Put the final answer in \\boxed{}.")


def initial_messages(problem: str) -> list[dict]:
    return [{"role": "user", "content": f"{problem}\n\n{INITIAL_INSTRUCTION}"}]


def revision_messages(problem: str, initial_text: str) -> list[dict]:
    return initial_messages(problem) + [
        {"role": "assistant", "content": initial_text},
        {"role": "user", "content": REVISION_INSTRUCTION},
    ]


def template_kwargs(model_key: str, cfg: dict) -> dict:
    """Llama 3.1's template stamps today's date into the system header: pin it.
    Qwen2.5 adds its default system message ('You are Qwen, created by Alibaba Cloud...');
    we keep and freeze that default."""
    if model_key == "llama":
        return {"date_string": cfg["decoding"]["llama_date_string"]}
    return {}


def render_ids(tok, messages: list[dict], model_key: str, cfg: dict) -> list[int]:
    out = tok.apply_chat_template(messages, tokenize=True, add_generation_prompt=True,
                                  **template_kwargs(model_key, cfg))
    if hasattr(out, "keys"):          # transformers 5 returns a BatchEncoding
        out = out["input_ids"]
    return list(out)


def render_text(tok, messages: list[dict], model_key: str, cfg: dict) -> str:
    return tok.apply_chat_template(messages, tokenize=False, add_generation_prompt=True,
                                   **template_kwargs(model_key, cfg))

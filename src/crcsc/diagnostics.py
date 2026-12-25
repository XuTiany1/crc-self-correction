"""Text diagnostics that use only the model's output (no references)."""
from __future__ import annotations


def repetition_fraction(text: str, n: int = 12, tail_words: int = 600) -> float:
    """Fraction of duplicated word n-grams in the last `tail_words` words."""
    w = (text or "").split()[-tail_words:]
    if len(w) < 2 * n:
        return 0.0
    grams = [tuple(w[i:i + n]) for i in range(len(w) - n + 1)]
    return 1.0 - len(set(grams)) / len(grams)


def is_loop(text: str, threshold: float = 0.3) -> bool:
    """Degenerate repetition: >= threshold of the tail's 12-grams are repeats."""
    return repetition_fraction(text) >= threshold

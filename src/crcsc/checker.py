"""Answer extraction and equivalence, shared by every condition.

extract(text, dataset): answer string, or None if there is none
equiv(pred, ref):       model answer vs reference
same_answer(a, b):      two model answers (symmetric)
None never matches anything, including another None.

math-verify uses signal-based timeouts, so call it from a process's main thread
(check_many uses worker processes).
"""
from __future__ import annotations
import re
from functools import lru_cache
from multiprocessing import Pool

from math_verify import parse, verify


def last_boxed(text: str | None) -> str | None:
    """Content of the last \\boxed{...} or \\fbox{...} (balanced braces); also `\\boxed 5`."""
    if not text:
        return None
    idx = max(text.rfind("\\boxed"), text.rfind("\\fbox"))
    if idx < 0:
        return None
    i = idx + (len("\\boxed") if text.startswith("\\boxed", idx) else len("\\fbox"))
    if i < len(text) and text[i] == " ":            # \boxed 5
        m = re.match(r" ([^\s$]+)", text[i:])
        return m.group(1) if m else None
    if i >= len(text) or text[i] != "{":
        return None
    depth = 0
    for j in range(i, len(text)):
        if text[j] == "{":
            depth += 1
        elif text[j] == "}":
            depth -= 1
            if depth == 0:
                ans = text[i + 1:j].strip()
                return ans or None
    return None  # unbalanced (e.g. truncated generation)


def gsm8k_reference(answer_field: str) -> str:
    """GSM8K gold: the text after '####', commas removed."""
    return answer_field.split("####")[-1].strip().replace(",", "")


_NUM = re.compile(r"-?\d[\d,]*(?:\.\d+)?")


def extract(text: str | None, dataset: str, finish_reason: str | None = None) -> str | None:
    """MATH: last \\boxed{}. GSM8K: last \\boxed{} if present, else the last number, unless the
    output was cut off at the token limit (finish_reason "length"): then there is no answer."""
    boxed = last_boxed(text)
    if boxed is not None or dataset == "math" or finish_reason == "length":
        return boxed
    nums = _NUM.findall(text or "")
    return nums[-1].replace(",", "") if nums else None


def _norm(s: str) -> str:
    s = _TEXT_WRAP.sub(r"\1", s)               # \text{4:30 p.m.} -> 4:30 p.m.
    s = s.strip().strip("$").strip().lower()
    s = s.replace("\\!", "").replace("\\,", "").replace("\\ ", "").replace("\\dfrac", "\\frac")
    s = s.replace("\\tfrac", "\\frac").replace("\\left", "").replace("\\right", "")
    s = re.sub(r"\s+", "", s)
    return s.rstrip(".")


_NUM_WORD_UNIT = re.compile(r"^(-?[\d,]*\.?\d+)\s+[A-Za-z][A-Za-z\s]*$")
_THOUSANDS = re.compile(r"^-?\d{1,3}(,\d{3})+(\.\d+)?$")


def _as_number(s: str) -> float | None:
    t = s.strip()
    if "," in t:                       # only thousands separators, never lists like "0,1"
        if not _THOUSANDS.match(t):
            return None
        t = t.replace(",", "")
    t = t.replace("\\$", "").replace("$", "").replace("\\%", "").replace("%", "")
    t = re.sub(r"\\text\{[^}]*\}", "", t).strip().rstrip(".")
    try:
        return float(t)
    except ValueError:
        return None


def _plain_symbols(x):
    """math-verify can give the same letter different assumptions (Symbol('i', real=True) vs
    real=False, e.g. '128i\\sqrt3' vs '128\\sqrt3 i'), which sympy treats as different symbols.
    Replace every symbol with an assumption-free one of the same name."""
    try:
        import sympy
        if isinstance(x, sympy.Basic) and x.free_symbols:
            return x.xreplace({sym: sympy.Symbol(sym.name) for sym in x.free_symbols})
    except Exception:
        pass
    return x


@lru_cache(maxsize=200_000)
def _parse(s: str):
    try:
        return [_plain_symbols(x) for x in parse(f"${s}$")]
    except Exception:
        return []


def _mv(gold: str, pred: str) -> bool:
    g, p = _parse(gold), _parse(pred)
    if not g or not p:
        return False
    try:
        return bool(verify(g, p))
    except Exception:
        return False


_SIMPLE_LHS = re.compile(r"^\s*[A-Za-z](_\{?\w+\}?)?\s*=(?!=)")


def _strip_simple_lhs(s: str) -> str:
    """'x = 4' -> '4' (single-variable left side only); 'x^2+y^2=13' is left alone."""
    m = _SIMPLE_LHS.match(s)
    return s[m.end():].strip() if m and "=" not in s[m.end():] else s


def _top_level_commas(s: str) -> int:
    depth, n = 0, 0
    for ch in s:
        if ch in "([{":
            depth += 1
        elif ch in ")]}":
            depth -= 1
        elif ch == "," and depth == 0:
            n += 1
    return n


def _structure_ok(a: str, b: str) -> bool:
    """Cheap guards against math-verify leniency: an equation never equals a bare value,
    and lists must have the same length."""
    if ("=" in a) != ("=" in b):
        return False
    if (":" in a) != (":" in b):       # a ratio 3:1 is not the number 3
        return False
    # '4t' is 4·t, not "4 tonnes" (math-verify drops t/m/s units): a digit-letter term never
    # equals a letter-free number. Expressions on both sides (2x vs x(x+2)) are left to math-verify.
    def bare(x):
        return re.sub(r"\\[A-Za-z]+", " ", _TEXT_WRAP.sub("", x))
    ba, bb = bare(a), bare(b)
    has_letter = lambda x: bool(re.search(r"[A-Za-z]", x))
    if (_DIGIT_LETTER.search(ba) and not has_letter(bb)) or (_DIGIT_LETTER.search(bb) and not has_letter(ba)):
        return False
    ca = 0 if _THOUSANDS.match(a.strip()) else _top_level_commas(a)
    cb = 0 if _THOUSANDS.match(b.strip()) else _top_level_commas(b)
    return ca == cb


_COLVEC = re.compile(r"\\begin\{([pb]matrix)\}(.*?)\\end\{\1\}", re.S)


_UNICODE = [("√", "\\sqrt"), ("π", "\\pi"), ("∞", "\\infty"), ("−", "-"), ("×", "\\times"),
            ("·", "\\cdot"), ("≤", "\\le"), ("≥", "\\ge"), ("°", "^\\circ"), ("∪", "\\cup")]
_SQRT_BARE = re.compile(r"\\sqrt(?![{\[])\s*(\d+|[A-Za-z])")
_FRAC_NOBRACE = re.compile(r"\\([dt]?frac)\s*(\\[A-Za-z]+|[A-Za-z0-9])\s*(\\[A-Za-z]+|[A-Za-z0-9])")
_DIGIT_LETTER = re.compile(r"\d[A-Za-z]")
_TEXT_WRAP = re.compile(r"\\(?:text|textbf|mathrm|mbox|textrm)\{([^{}]*)\}")


def _canon(s: str) -> str:
    """Pre-parse cleanup: drop LaTeX thin spaces (32,\\!000 -> 32,000) and turn a column
    vector \\begin{pmatrix}a\\\\b\\end{pmatrix} into the tuple (a,b)."""
    for sp in ("\\!", "\\,", "\\;", "\\:"):
        s = s.replace(sp, "")
    for u, tex in _UNICODE:                    # model wrote unicode math (12√5, 960π)
        s = s.replace(u, tex)
    s = _SQRT_BARE.sub(r"\\sqrt{\1}", s)       # \sqrt5 / √5 -> \sqrt{5}
    s = re.sub(r"(\d)(?:st|nd|rd|th)\b", r"\1", s)   # ordinals: 12th -> 12
    s = _FRAC_NOBRACE.sub(r"\\\1{\2}{\3}", s)   # \frac\pi4 -> \frac{\pi}{4} (math-verify mangles it)

    def col(m):
        body = m.group(2)
        if "&" in body:                       # a real matrix, leave it
            return m.group(0)
        parts = [x.strip() for x in body.split("\\\\") if x.strip()]
        return "(" + ",".join(parts) + ")" if len(parts) > 1 else m.group(0)
    return _COLVEC.sub(col, s).strip()


_FUNC_CALL = re.compile(r"^\s*[A-Za-z]\s*\([^()=]*\)\s*$")
_FUNC_NAMES = r"\\(?:sin|cos|tan|cot|sec|csc|arcsin|arccos|arctan|log|ln|exp|det)(?![A-Za-z])"
# the function name with optional sub/superscripts: \sin^2, \log_{10}, \tan^{-1}
_NAMED_FUNC = re.compile(r"^\s*" + _FUNC_NAMES + r"(?:\s*[_^]\s*(?:\{[^{}]*\}|\\[A-Za-z]+|\w))*\s*")
_TOP_LEVEL_OP = re.compile(r"[+\-*/=<>,]|\\(?:cdot|times|div|pm|mp|le|ge|leq|geq|neq)(?![A-Za-z])|" + _FUNC_NAMES)


def _is_single_named_func(lhs: str) -> bool:
    """The whole string is one named function applied to one argument: \\tan (x+y), \\det \\mathbf{R},
    \\sin^2 x. False for \\sin^2 x + \\cos^2 x, \\sin x \\cos x, \\tan(x) y."""
    lhs = lhs.replace("\\left", "").replace("\\right", "")
    m = _NAMED_FUNC.match(lhs)
    arg = lhs[m.end():].strip() if m else ""
    if not arg:
        return False
    top, depth, first_close = [], 0, None
    for i, ch in enumerate(arg):
        if ch in "([{":
            depth += 1
        elif ch in ")]}":
            depth -= 1
            if depth < 0:
                return False
            if depth == 0 and first_close is None:
                first_close = i
        elif depth == 0:
            top.append(ch)
            continue
        top.append(" ")                        # hide everything inside brackets
    if depth != 0:
        return False
    if arg[0] in "([" and first_close != len(arg) - 1:
        return False                           # something follows the parenthesized argument
    return not _TOP_LEVEL_OP.search("".join(top))


def _lhs_reducible(lhs: str) -> bool:
    """LHS is a single variable / function call (x, a_1, f(2), k(x), \\tan(x+y), \\det R) or has no variables at all
    (\\tan 15^\\circ, 11+45). Anything else (x^2+y^2) makes the prediction a real equation."""
    if _SIMPLE_LHS.match(lhs + "=") or _FUNC_CALL.match(lhs) or _is_single_named_func(lhs):
        return True
    bare = re.sub(r"\\[A-Za-z]+", " ", _TEXT_WRAP.sub("", lhs))
    return not re.search(r"[A-Za-z]", bare)


def _last_rhs(pred: str, ref: str) -> str:
    """Prediction 'LHS = RHS' vs a non-equation reference: compare the last RHS, but only if the
    LHS is reducible (see _lhs_reducible): '\\tan 15^\\circ = 2-\\sqrt{3}' -> '2-\\sqrt{3}',
    'f(2) = 7' -> '7'; 'x^2+y^2=13' stays an equation. Not for lists ('a=1, b=2')."""
    if "=" in pred and "=" not in ref and _top_level_commas(pred) == 0:
        lhs, rhs = pred.split("=", 1)[0].strip(), pred.rsplit("=", 1)[1].strip()
        if rhs and _lhs_reducible(lhs):
            return rhs
    return pred


def equiv(pred: str | None, ref: str | None) -> bool:
    if pred is None or ref is None:
        return False
    pred, ref = _canon(pred), _canon(ref)
    pred, ref = _strip_simple_lhs(pred), _strip_simple_lhs(ref)
    pred = _last_rhs(pred, ref)
    if not pred or not ref:
        return False
    if _norm(pred) == _norm(ref):
        return True
    a, b = _as_number(pred), _as_number(ref)
    if a is None and b is not None:            # "12 ounces" vs 12 (plain-word unit, space required)
        m = _NUM_WORD_UNIT.match(pred)
        if m:
            a = _as_number(m.group(1))
    if a is not None and b is not None:
        return abs(a - b) <= 1e-6 * max(1.0, abs(b))
    if not _structure_ok(pred, ref):
        return False
    return _mv(ref, pred)


def same_answer(a: str | None, b: str | None) -> bool:
    """Symmetric equivalence between two model answers."""
    if a is None or b is None:
        return False
    return equiv(a, b) or equiv(b, a)


def _equiv_star(args):
    return equiv(*args)


def _same_star(args):
    return same_answer(*args)


def check_many(pairs, fn: str = "equiv", processes: int = 4, chunksize: int = 256) -> list[bool]:
    """Parallel equiv/same_answer over (a, b) pairs using worker processes."""
    f = _equiv_star if fn == "equiv" else _same_star
    pairs = list(pairs)
    if processes <= 1 or len(pairs) < 2000:
        return [f(p) for p in pairs]
    with Pool(processes) as pool:
        return pool.map(f, pairs, chunksize=chunksize)

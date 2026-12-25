"""Answer extraction and equivalence."""
import random
import pytest
from crcsc.checker import extract, equiv, same_answer, check_many

T, F = True, False
EQUIV_CASES = [  # (pred, ref, expected)
    (r"\frac12", "0.5", T), (r"\dfrac{1}{2}", r"\frac{1}{2}", T), ("1/2", r"\frac{1}{2}", T),
    (r"\tfrac{3}{4}", "0.75", T), (r"2\sqrt{2}", r"\sqrt{8}", T), (r"\sqrt{2}/2", r"\frac{\sqrt2}{2}", T),
    (r"[1,2)", r"[1,2)", T), (r"[1,2]", r"[1,2)", F), (r"(-\infty, 3]", r"(-\infty,3]", T),
    (r"(1,2)", r"(2,1)", F), (r"\{1,2\}", r"\{2,1\}", T),
    (r"5\text{ cm}", "5", T), (r"90^\circ", "90", T), (r"10^{\circ}", "10", T),
    (r"\$5", "5", T), (r"5\text{ dollars}", "5", T), (r"x=3", "3", T),
    ("1,000", "1000", T), (r"\pi/2", r"\frac{\pi}{2}", T), (r"x^2+2x", r"x(x+2)", T),
    (r"\text{Monday}", r"\text{Monday}", T), (r"\text{(A)}", r"\text{(A)}", T),
    (r"\begin{pmatrix}1\\2\end{pmatrix}", r"\begin{pmatrix}1\\2\end{pmatrix}", T),
    (r"\begin{pmatrix}1\\2\end{pmatrix}", r"\begin{pmatrix}2\\1\end{pmatrix}", F),
    ("-3", "3", F), ("2", "3", F), ("0.333", r"\frac13", F), (r"\text{odd}", r"\text{even}", F),
    (r"\frac{1}{3}", r"\frac{1}{3}", T), (r"3\sqrt{3}", r"\sqrt{27}", T), ("12", "12.0", T),
    ("18.00", "18", T), (r"-\frac{1}{2}", "-0.5", T), (r"\frac{-1}{2}", r"-\frac{1}{2}", T),
    ("7", r"\frac{7}{1}", T), (r"\infty", r"\infty", T), ("4", "40", F), ("1", "-1", F),
    (None, "3", F), ("3", None, F), ("", "3", F),
    # regressions found by the random-pair probe
    ("1", "0,1", F), ("0,1", "1", F), ("13", "x^2 + y^2 = 13", F),
    # cases found by hand-checking model outputs
    (r"\begin{pmatrix}-3\\-2\\9\end{pmatrix}", "(-3, -2, 9)", T),
    ("(-3, -2, 9)", r"\begin{pmatrix}-3\\-2\\9\end{pmatrix}", T),
    (r"\begin{pmatrix}-3\\-2\\9\end{pmatrix}", "(-3, -2, 8)", F),
    (r"\begin{pmatrix}1&2\\3&4\end{pmatrix}", r"\begin{pmatrix}1&2\\3&4\end{pmatrix}", T),
    (r"\tan 15^\circ = 2 - \sqrt{3}", r"2 - \sqrt{3}", T),
    (r"\tan 15^\circ = 2 + \sqrt{3}", r"2 - \sqrt{3}", F),
    ("32000", r"32,\!000", T), (r"32,\!000", "32000", T), (r"1,\!234,\!567", "1234567", T),
    ("x^2+y^2=13", "13", F),        # LHS has variables: a real equation, not the value 13
    # reducible LHS: single variable / function call, or no variables at all
    ("f(2) = 7", "7", T), ("f(2) = 8", "7", F), ("k(x) = 3 - \\sqrt{x-3}", "3-\\sqrt{x-3}", T),
    ("11+45 = 56", "56", T), ("11+45 = 57", "56", F), ("a_1 = 5", "5", T),
    (r"\tan (x+y) = 20", "20", T), (r"\det \mathbf{R} = -1", "-1", T), (r"\sin x = \frac12", r"\frac{\pi}{6}", F),
    ("x = 2+3 = 5", "5", T), ("2x+1 = 7", "7", F), ("x^2 = 4", "4", F),
    ("a=1, b=2", "2", F),           # lists are not reduced to their last RHS
    # more spot-check fixes (llama A41, A49)
    ("12√5", r"12\sqrt{5}", T), ("960π", r"600\pi", F), ("600π", r"600\pi", T), ("√2/2", r"\frac{\sqrt{2}}{2}", T),
    ("4:30 p.m.", r"\text{4:30 p.m.}", T), ("4:30 a.m.", r"\text{4:30 p.m.}", F),
    ("Evelyn", r"\text{Evelyn}", T), ("east", r"\text{west}", F),
    (r"-128 - 128i\sqrt{3}", r"-128 - 128 \sqrt{3} i", T), (r"-128 + 128i\sqrt{3}", r"-128 - 128 \sqrt{3} i", F),
    ("20x + 23y + 26z - 69 = 0", "0", F), (r"\frac{x^2}{16} - \frac{y^2}{9} = 1", "1", F),
    ("2", r"\frac \pi4 + 2 - \sqrt2", F), (r"\frac\pi4 + 2 - \sqrt2", r"\frac{\pi}{4} + 2 - \sqrt{2}", T),
    (r"\frac12", "0.5", T), ("4", "4t", F), ("4t", "4t", T), ("4t", "4", F), ("5 cm", "5", T),
    ("12th", "12", T), (r"12^{\mathrm{th}}", "12", T), ("21st", "21", T), ("11th", "12", F),
    ("3:1", "3", F), ("3", "3:1", F), ("3:1", "3 : 1", T),
    ("3i+2", "2+3i", T), ("2-3i", "2+3i", F),
    ("12 ounces", "12", T), ("13 ounces", "12", F), ("2k", "2", F), ("1,200 dollars", "1200", T),
    ("x = 4", "4", T), ("4", "x=4", T), ("y=2x+3", "y = 2x + 3", T), ("1,2", "2,1", T),
    ("1,2", "1,2,3", F), ("1,000", "1000", T), ("1,000,000", "10^6", T),
]


@pytest.mark.parametrize("pred,ref,expected", EQUIV_CASES)
def test_equiv(pred, ref, expected):
    assert equiv(pred, ref) == expected


def test_extract_math():
    assert extract(r"... so the answer is $\boxed{\frac{1}{2}}$.", "math") == r"\frac{1}{2}"
    assert extract(r"\boxed{1} wait \boxed{2}", "math") == "2"
    assert extract("The answer is 5.", "math") is None          # MATH requires a box
    assert extract(r"\boxed{\frac{1}{2", "math") is None        # truncated
    assert extract(r"\boxed{}", "math") is None


def test_extract_gsm8k():
    assert extract(r"Total is \boxed{1,200} dollars", "gsm8k") == "1,200"
    assert extract("So she earns $1,200 per month.", "gsm8k") == "1200"
    assert extract("He has 3 apples and then 4.5 more", "gsm8k") == "4.5"
    assert extract("no numbers here", "gsm8k") is None
    assert equiv(extract("answer: 1,200.", "gsm8k"), "1200")


def test_none_never_same():
    assert not same_answer(None, None)
    assert not same_answer(None, "1")


def test_same_answer_symmetric():
    rng = random.Random(0)
    pool = [c[0] for c in EQUIV_CASES if c[0]] + [c[1] for c in EQUIV_CASES if c[1]]
    for _ in range(300):
        a, b = rng.choice(pool), rng.choice(pool)
        assert same_answer(a, b) == same_answer(b, a), (a, b)


def test_check_many_matches_serial():
    pairs = [(p, r) for p, r, _ in EQUIV_CASES] * 60   # > 2000 → parallel path
    assert check_many(pairs, processes=4) == [equiv(p, r) for p, r in pairs]


@pytest.mark.parametrize("pred,ref,expected", [
    (r"\sin^2 x + \cos^2 x = 1", "1", False),
    (r"\sin x \cos x = 1", "1", False),
    (r"\tan(x) + y = 3", "3", False),
    (r"\log x - \log y = 2", "2", False),
    (r"\tan (x+y) = 20", "20", True),
    (r"\tan\left(x+y\right) = 20", "20", True),
    (r"\det \mathbf{R} = -1", "-1", True),
    (r"\log_{2} x = 3", "3", True),
    (r"\cos \frac{x}{2} = 5", "5", True),
])
def test_named_function_lhs(pred, ref, expected):
    assert equiv(pred, ref) == expected


def test_extract_gsm8k_truncated():
    # complete box: extracted normally, truncated or not
    assert extract(r"so \boxed{12} and then 7 more", "gsm8k", "length") == "12"
    assert extract(r"so \boxed{12} and then 7 more", "gsm8k", "stop") == "12"
    # cut off without a complete box: no answer
    assert extract("step 3: 4 + 5 = 9, step 4: 9", "gsm8k", "length") is None
    assert extract(r"the answer is \boxed{12", "gsm8k", "length") is None
    # finished without a box: last-number rule
    assert extract("so the answer is 9.", "gsm8k", "stop") == "9"


def test_extract_math_ignores_finish_reason():
    for t in (r"\boxed{3}", r"\boxed{3", "the answer is 3", None):
        assert extract(t, "math", "length") == extract(t, "math", "stop") == extract(t, "math")

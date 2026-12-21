#!/usr/bin/env python3
"""Upgrade the OE Markdown source to math-aware, LaTeX-backed editorial Markdown."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
SOURCE_BACKUP = Path("/mnt/data/_OE_Computational_Techniques_v1_backup/OE_Computational_Techniques_Guide.md")
SRC = ROOT / "OE_Computational_Techniques_Guide.md"
s = SOURCE_BACKUP.read_text(encoding="utf-8")

# Replace the previous CSS cover with a deliberate LaTeX title page.
cover_start = s.index("::: {.cover}")
cover_end = s.index(":::", cover_start + len("::: {.cover}")) + 3
cover = r'''\begin{titlepage}
\thispagestyle{empty}
\pagecolor{Ink}
\color{PaperStrong}
\vspace*{20mm}
{\sffamily\bfseries\color{Gold}\large PCCOE\; /\; OPEN ELECTIVE\; /\; SEMESTER IV\par}
\vspace{17mm}
{\sffamily\bfseries\fontsize{37}{43}\selectfont COMPUTATIONAL\par}
{\sffamily\bfseries\fontsize{37}{43}\selectfont TECHNIQUES\par}
\vspace{7mm}
{\sffamily\fontsize{16}{21}\selectfont\color{RustSoft} Statistics\; ·\; Probability\; ·\; Inference\; ·\; Optimization\par}
\vspace{12mm}
{\color{Gold}\rule{0.21\textwidth}{1.5pt}\par}
\vspace{8mm}
{\rmfamily\large A numerical field guide for engineering students\par}
\vspace{3mm}
{\sffamily\small\color{PaperStrong!78} Concepts, derivations, worked problems, decision procedures and verified computations.\par}
\vfill
\noindent\begin{tabular}{@{}p{0.47\textwidth}p{0.47\textwidth}@{}}
{\sffamily\bfseries\color{Gold}\small COURSE} & {\sffamily\bfseries\color{Gold}\small EDITION}\\[-1pt]
{\large BSH24OE07} & {\large 2.0\; /\; 21 DEC 2026}\\[8pt]
{\sffamily\bfseries\color{Gold}\small PROGRAMME} & {\sffamily\bfseries\color{Gold}\small ASSESSMENT}\\[-1pt]
S.Y. B.Tech Computer Engineering & FA 20\; +\; SA 30\; =\; 50 marks\\[8pt]
{\sffamily\bfseries\color{Gold}\small INSTITUTION} & {\sffamily\bfseries\color{Gold}\small SYLLABUS}\\[-1pt]
PCCOE\; ·\; Regulation 2023 & Semester IV\; ·\; 30 contact hours
\end{tabular}
\vspace{11mm}
{\sffamily\small\color{PaperStrong!72} Numerical checks: Python 3.13.5 · NumPy 2.3.5 · SciPy 1.17.0\par}
\end{titlepage}
\pagecolor{Paper}
\color{Ink}
\clearpage
'''
s = s[:cover_start] + cover + s[cover_end:]

# Remove accidental HTML pagination wrappers; let LaTeX keep labels with their tables.
s = re.sub(r'<p class="keep-with-next"><strong>(.*?)</strong></p>', r'**\1**', s)
s = re.sub(r'<p class="keep-with-next">(.*?)</p>', r'**\1**', s)

# Update build metadata on the cover was replaced above; keep the exact original assessment scope.

# Math notation conversion. This only runs on inline-code spans outside fenced code blocks.
SUBS = {
    "₀":"_0", "₁":"_1", "₂":"_2", "₃":"_3", "₄":"_4", "₅":"_5", "₆":"_6", "₇":"_7", "₈":"_8", "₉":"_9",
    "ᵢ":"_i", "ⱼ":"_j", "ᵣ":"_r", "ₓ":"_x", "ᵧ":"_y", "ₙ":"_n", "ₘ":"_m", "ₚ":"_p",
}
SUPS = {"²":"^2", "³":"^3", "⁴":"^4", "ⁿ":"^n", "ˣ":"^x", "ʳ":"^r", "⁻":"-"}
GREEK = {"Σ":r"\sum", "μ":r"\mu", "σ":r"\sigma", "χ":r"\chi", "α":r"\alpha", "β":r"\beta", "γ":r"\gamma", "θ":r"\theta", "λ":r"\lambda", "Φ":r"\Phi", "π":r"\pi"}

def convert_math(t: str) -> str:
    # Named composite symbols first.
    t = t.replace("x̄w", r"\bar{x}_w").replace("x̄", r"\bar{x}").replace("ȳ", r"\bar{y}")
    t = t.replace("bᵧₓ", r"b_{yx}").replace("bₓᵧ", r"b_{xy}")
    t = t.replace("ⁿ⁻ˣ", r"^{n-x}").replace("Σᵢ₌₁⁴", r"\sum_{i=1}^{4}").replace("∫₀³", r"\int_0^3")
    t = t.replace("√σ²", r"\sqrt{\sigma^2}").replace("√s²", r"\sqrt{s^2}").replace("√{", r"\sqrt{")
    t = t.replace("ŷ", r"\hat{y}").replace("p̂", r"\hat{p}")
    t = t.replace("μ′r", r"\mu'_r")
    t = t.replace(r"\|", r"\mid")
    t = t.replace("∩", r"\cap ").replace("∪", r"\cup ").replace("∈", r"\in ")
    t = t.replace("∞", r"\infty")
    # Roots with braces or brackets, then simple roots.
    t = re.sub(r"√\{([^{}]+)\}", r"\\sqrt{\1}", t)
    t = re.sub(r"√\[([^\]]+)\]", r"\\sqrt{\1}", t)
    t = re.sub(r"√([A-Za-z0-9]+)", r"\\sqrt{\1}", t)
    # Unicode Greek, operators, subscripts and superscripts.
    for a, b in GREEK.items(): t = t.replace(a, b)
    for a, b in SUBS.items(): t = t.replace(a, b)
    for a, b in SUPS.items(): t = t.replace(a, b)
    t = t.replace("−", "-").replace("×", r"\times ").replace("≤", r"\le ").replace("≥", r"\ge ").replace("≈", r"\approx ").replace("±", r"\pm ")
    t = t.replace("′", r"'").replace("%", r"\%")
    t = re.sub(r"\\sum(?=[A-Za-z(])", r"\\sum ", t)
    t = re.sub(r"([A-Za-z])_([A-Za-z0-9])_([A-Za-z0-9])", r"\1_{\2\3}", t)
    t = t.replace(r"\midB", r"\mid B")
    t = t.replace("e^(-\\lambda)", r"e^{-\lambda}")
    t = re.sub(r"(?<![A-Za-z])ln(?=\()", r"\\ln", t)
    t = re.sub(r"\\mu([A-Za-z])", r"\\mu_{\1}", t)
    # Standard statistical notation and named operators.
    t = re.sub(r"\bC\(([^,()]+),\s*([^()]+)\)", r"\\binom{\1}{\2}", t)
    t = re.sub(r"\bVar\(([^()]+)\)", r"\\operatorname{Var}(\1)", t)
    t = re.sub(r"\bSD\b", r"\\mathrm{SD}", t)
    t = re.sub(r"\bCV\b", r"\\mathrm{CV}", t)
    t = re.sub(r"\bSE\b", r"\\mathrm{SE}", t)
    t = re.sub(r"\bMS_between\b", r"\\mathrm{MS}_{\\text{between}}", t)
    t = re.sub(r"\bMS_within\b", r"\\mathrm{MS}_{\\text{within}}", t)
    t = re.sub(r"\bR²\b", r"R^2", t)
    # Normalize a tilde used as a distribution relation, not as a word separator.
    t = re.sub(r"(?<=[A-Za-z0-9)])\s*~\s*(?=[A-Za-z])", r"\\sim ", t)
    # Long-name CV in the original source is a mathematical ratio.
    t = t.replace("(standard deviation / mean)", r"\left(\frac{\mathrm{SD}}{\bar{x}}\right)")
    # Use scalable fractions for common single-token ratios.
    t = re.sub(r"(?<![A-Za-z])([A-Za-z\\{}]+)\s*/\s*([A-Za-z0-9\\{}]+)", r"\\frac{\1}{\2}", t) if False else t
    return t

MATH_CHARS = set("ΣμσχαγβθλΦπ√≤≥≈×−±²³⁴ⁿˣʳ₀₁₂₃₄₅₆₇₈₉ᵢⱼᵣₓᵧₙₘₚ∩∪∈∞′")

def is_math_span(t: str) -> bool:
    if any(c in t for c in MATH_CHARS): return True
    if "=" in t or "<=" in t or ">=" in t or "->" in t or "^" in t: return True
    if re.match(r"^(?:P|E|Var|CV|SE|SD|H_[01]|H₀|H₁|X\s*~|df\s*=|R\^?2\s*=)\s*\(", t): return True
    if re.match(r"^(?:P|E|Var|CV|SE|SD|df|z|t|F|H₀|H₁|H_0|H_1)\s*=", t): return True
    if re.match(r"^[A-Za-z]\s*[+*/^-]\s*", t) and re.search(r"\d|[A-Za-z]", t): return True
    return False

def convert_inline_code(line: str) -> str:
    return re.sub(r"`([^`]+)`", lambda m: r"\(" + convert_math(m.group(1)) + r"\)" if is_math_span(m.group(1)) else m.group(0), line)

# Convert math quote blocks to display-aligned equations. Plain instructional quotes remain quotes.
lines = s.splitlines()
out = []
i = 0
while i < len(lines):
    if lines[i].startswith("> ") or lines[i] == ">":
        j = i
        block = []
        while j < len(lines) and (lines[j].startswith("> ") or lines[j] == ">"): 
            block.append(lines[j][2:] if lines[j].startswith("> ") else "")
            j += 1
        formula_lines = []
        prose_lines = []
        for raw in block:
            m = re.search(r"`([^`]+)`", raw)
            if m and is_math_span(m.group(1)):
                label = raw[:m.start()].strip()
                expr = convert_math(m.group(1))
                suffix = raw[m.end():].strip()
                if label.endswith(":"): label = label[:-1]
                if label:
                    lhs = r"\text{" + re.sub(r"([%&_#])", r"\\\1", label) + r"}:\quad & "
                else:
                    lhs = "& "
                formula_lines.append(lhs + expr)
                if suffix.strip(" ."):
                    prose_lines.append(convert_inline_code(suffix.strip()))
            else:
                prose_lines.append(raw.strip())
        if formula_lines:
            out.append(r"\[")
            if len(formula_lines) == 1:
                out.append(r"\begin{aligned}" + formula_lines[0] + r"\end{aligned}")
            else:
                out.append(r"\begin{aligned}")
                out.append((" " + chr(92)*2 + "\n").join(formula_lines))
                out.append(r"\end{aligned}")
            out.append(r"\]")
            out.append("")
            for p in prose_lines:
                if p: out.append(convert_inline_code(p))
        else:
            out.extend(convert_inline_code("> " + p if p else ">") for p in block)
        i = j
    else:
        # Fence tracking is needed: do not touch inline backticks in executable blocks.
        out.append(lines[i])
        i += 1

# Second pass converts inline formula spans outside fenced code blocks only.
final_lines = []
in_fence = False
for line in out:
    if line.strip().startswith("```"):
        in_fence = not in_fence
        final_lines.append(line)
        continue
    if in_fence:
        final_lines.append(line)
    elif line.startswith(r"\[") or line.startswith(r"\begin{aligned}") or line.startswith(r"\end{aligned}") or line.startswith(r"\]"):
        final_lines.append(line)
    else:
        final_lines.append(convert_inline_code(line))
s = "\n".join(final_lines) + "\n"

# Insert actual vector charts at the point where the reader has the needed concept.
needle = "Regression line: **`ŷ = 2.2 + 0.6x`**. The computed correlation is `r = 0.774597`, so `R² = 0.6` for this simple linear regression with an intercept."
if needle in s:
    s = s.replace(needle, needle + "\n\n![Figure 1. Observed pairs and the least-squares regression line; the fitted line passes through the sample means.](diagrams/regression_fit.pdf){width=88%}", 1)
needle = "**Worked example:** marks are normally distributed with mean 70 and SD 10. Find `P(60<X<80)`."
if needle in s:
    s = s.replace(needle, "![Figure 2. Normal density for the worked example; the central interval spans one standard deviation on each side of the mean.](diagrams/normal_interval.pdf){width=88%}\n\n" + needle, 1)
needle = "New cost: `1715 + 6(−52) = 1403`."
if needle in s:
    s = s.replace(needle, needle + "\n\n![Figure 3. The closed MODI loop for entering cell S3–D2; plus and minus positions alternate around the loop.](diagrams/modi_loop.pdf){width=82%}", 1)
# Existing diagrams become figures 4–6 in document order.
s = s.replace("![Figure 1. Test selection guide]", "![Figure 4. Test-selection flow: choose the test from the outcome type, design and known population quantities]")
s = s.replace("![Figure 2. Transportation solution workflow]", "![Figure 5. Transportation workflow from balancing and initial feasible allocation to MODI optimality check]")
s = s.replace("![Figure 3. Hungarian method workflow]", "![Figure 6. Hungarian method: reductions, zero cover, matrix adjustment and independent assignments]")

# Replace the outdated build metadata in the ending record.
s = s.replace("| 1.0 | 20 Dec 2026 | First OE guide; all four syllabus units; solved statistics, distributions, tests, transportation and assignment numericals; Python verification and independent optimization checks. |", "| 1.0 | 20 Dec 2026 | First HTML-based pilot guide and numerical verifier. |\n| 2.0 | 21 Dec 2026 | Rebuilt using the `create-educational-pdfs` skill: warm-paper editorial system, typeset mathematics, six rendered figures, expanded traceability, XeLaTeX PDF pipeline and full rendered-page QA. |")

SRC.write_text(s, encoding="utf-8")
print(f"Prepared {SRC} ({len(s.splitlines())} lines).")

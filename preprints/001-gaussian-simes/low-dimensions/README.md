**English**　|　[中文](README.zh-CN.md)

# Two-sided Gaussian Simes tests in dimensions three and four

**Francis Xiatian Zhang** · Research draft, revision 2 · 15 December 2026

[Full paper](paper.pdf) · [Main text](paper.md) · [Related work](../../../statistics/gaussian-simes/REFERENCES.md) · [Reproduction](../../../statistics/gaussian-simes/REPRODUCE.md) · [Formal verification](../../../statistics/gaussian-simes/formal/README.md)

Can the Simes p-value for three two-sided Gaussian tests control the probability of a false rejection at every level under the global null? This computer-assisted draft gives an argument allowing arbitrary signs and singular correlation matrices. Independent review is pending.

| Tests | Correlation matrix | Levels covered | Argument |
| --- | --- | --- | --- |
| 3 | Unrestricted | $0<\alpha<1$ | §§3–7, Appendices A1–A3 |
| 4 | Unrestricted | $0<\alpha\le0.05$ or $0.9999\le\alpha<1$ | §§8–9, Appendices B and C |
| 4 | Rank at most two | $0<\alpha<1$ | §§10–14 and the lower four-test range |

Within these ranges, equality holds exactly when merging identical p-values leaves independent groups. The intermediate levels for four unrestricted tests and the general conjecture remain unresolved here. Section 2 identifies overlap with earlier work, in particular for four tests at low levels.

## Citation

Zhang, Francis Xiatian (2026). *Two-sided Gaussian Simes tests in dimensions three and four*. Research draft, revision 2, 15 December.

[Download BibTeX](paper.bib) · [Citation metadata](../../../CITATION.cff) · [Project home](../../../statistics/gaussian-simes/README.md)

I chose the problem and directed this project out of personal interest in experiencing AI-assisted research. OpenAI Codex developed the arguments, wrote the paper and code, and ran the initial checks. Credit for prior work belongs to its authors. I make no claim of priority.

## Verification and typesetting

Section 15 maps the claims to the 17 numerical records, the Lean declarations and the remaining analytic obligations. The [English proof of the lower four-test range](../../../statistics/gaussian-simes/notebook/1046-1062/proof.md) retains the original note numbers. Use the [reproduction guide](../../../statistics/gaussian-simes/REPRODUCE.md) to run mathematical checks separately.

In a full checkout, run the following here using Node.js 22, npm, Python 3, Chrome or Chromium, Liberation fonts, Noto Serif CJK SC and Noto Sans CJK SC. Set CHROME and PYTHON to override the executables. Check mode parses the formulas and resolves local manuscript links. The last command builds separate English and Chinese PDFs. Browser and font versions can affect pagination.

~~~sh
npm ci --ignore-scripts
python3 -m pip install pikepdf==9.11.0
node build.cjs --check
node build.cjs
~~~

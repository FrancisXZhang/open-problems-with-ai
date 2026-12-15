**English**　|　[中文](README.zh-CN.md)

# 251–255 · Groups of nearly identical tests

[Main draft](../250-fourteen-fifteenths.md) · [Checks](../../REPRODUCE.md) · [All notes](../)

**Scope**　These drafts require sufficiently small $\alpha$. They give no numerical cutoff. The arguments await independent review.

## An equal-weight example

[Note 255, §3](255-block-transfer.md) allows any $m\ge 4/\alpha$. Set aside $N=\lfloor m\alpha/2\rfloor$ tests and split the rest as evenly as possible into two groups. Put $V=N/m$. Each group has a representative. For every member the distance $\sqrt{1-\rho^2}$ to its own representative must be at most $\alpha V/\sqrt{1+\log(1/V)}$.

For each of the $N$ remaining tests, take the larger of its two absolute correlations with the representatives. All these maxima must be at most $0.9$, and at least a fraction $\alpha^{1/10}$ must reach $1/4$. Under these assumptions the draft bounds the rejection probability by $\alpha-\alpha V\alpha^{57/100}$. The two representatives can have any correlation.

## Proof map

| Notes | Main step |
| --- | --- |
| [251](251-heavy-obstruction.md) · [252](252-anchor-integral.md) | A triple sum fails at exponent $0.937$. Conditioning on the central test recovers the leading term of the deficit in this example. |
| [253](253-anchor-range.md) | With one dominant test, some of the remaining tests can be uncorrelated with it. |
| [254](254-block-integral.md) | Along a fixed Gaussian direction, the sets of other main tests exceeding it are nested. |
| [255](255-block-transfer.md) | Replace whole groups, controlling the total weight of the exceptional coordinates. |

The proof uses [Note 217](../217-standalone.md) for the main tests. Allowing arbitrarily many remaining tests also uses the event estimate in [Note 197](../182-216/197-uniform-small.md). For $\log N\le\alpha^{-1/2}$ in the example, the calculation in Note 252 suffices in place of Note 197.

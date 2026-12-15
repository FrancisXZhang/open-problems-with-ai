**English**　|　[中文](README.zh-CN.md)

# 398–405 · First crossings

[Subset criterion](402-shift-overlap.md) · [First crossing](404-crossing-profile.md) · [Example](405-two-populations.md) · [Checks](../../REPRODUCE.md)

**Partial draft awaiting independent review**

At a p-value threshold $u$, compare the observed count with its null expectation $mu$. Simes rejects if this ratio ever reaches $1/\alpha$ as $u$ decreases from 1.

Let $m\to\infty$ under [condition (1)](399-subset-gain.md) and $\alpha\to1/h\in(0,1)$. If the rejection probability approaches the level, [Note 404](404-crossing-profile.md) derives the following law along a subsequence for every continuity point $0<x<1$ of a nonincreasing function $b$. Here $S\to\infty$ and $S\le\log m$.

$$
 H_t=\frac{\#\{i:p_i\le e^{-t}\}}{m e^{-t}},\qquad
 H_{xS}\xrightarrow{\Pr} b(x),\qquad
 \Pr\left(\sup_{0\le t\le xS}H_t\ge1/\alpha\right)
 \longrightarrow \frac{1-b(x)}{h-b(x)} .
$$

At 5%, if $b(x)=1/2$, the limiting probability of having crossed by that point must be $1/39$. This conditional example leaves the existence of such a sequence open.

| Notes | Argument |
| --- | --- |
| [398](398-retained-labels.md) → [399](399-subset-gain.md) | Bound the full rejection probability using a subset |
| [400](400-early-counts.md) → [401](401-retained-squares.md) | Derive concentration and a necessary bound on squared correlations |
| [402](402-shift-overlap.md) | Test the condition using entries of the correlation matrix |
| [403](403-prefix-equivalence.md) → [404](404-crossing-profile.md) | Locate the first crossing and isolate a smaller problem |
| [405](405-two-populations.md) | Apply the subset criterion to a singular family |

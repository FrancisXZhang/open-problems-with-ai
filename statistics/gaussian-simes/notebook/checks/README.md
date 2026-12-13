# Earlier calculations / 早期复算命令

[Current checks / 当前复算](../../REPRODUCE.md) · [Outputs / 输出](../results/) · [Notes / 笔记](../)

For older notes, set up the [environment](../../REPRODUCE.md) and run the commands you need from this directory. Starting at the repository root, use the following path.\
复查早期笔记时，先[配置环境](../../REPRODUCE.md)，再从仓库根目录进入本目录，按需展开下列命令。

~~~sh
cd statistics/gaussian-simes/notebook/checks
~~~

The groups follow the original index. They include numerical exploration and finite checks. The [guard](guard.py) stops a run if available space reaches 30 GB or less.\
分组沿用原索引。下列命令包含数值探索和有限检查。[监测程序](guard.py)在剩余空间降至 30 GB 或以下时停止计算。

<details>
<summary>Basic identities / 基本恒等式</summary>

~~~sh
python3 guard.py -- python3 audit_dense.py
python3 guard.py -- python3 audit_critical.py
python3 guard.py -- python3 audit_bridge.py
python3 guard.py -- python3 audit_constant.py
python3 guard.py -- python3 audit_blocks.py
python3 guard.py -- python3 audit_local.py
python3 guard.py -- python3 audit_independent.py
python3 guard.py -- python3 audit_star.py
python3 guard.py -- python3 audit_promotion.py
python3 guard.py -- python3 audit_entry.py
~~~

</details>

<details>
<summary>Dimension and angular bounds / 维数与角度界</summary>

~~~sh
python3 guard.py -- env python3 certify_dimension.py
python3 guard.py -- env python3 certify_ramps.py
python3 guard.py -- env python3 certify_limit.py
python3 guard.py -- env python3 certify_ray.py
python3 guard.py -- env python3 certify_angular.py
python3 guard.py -- env OPENBLAS_NUM_THREADS=1 python3 certify_relaxed.py
python3 guard.py -- env OPENBLAS_NUM_THREADS=1 python3 certify_pair.py
python3 guard.py -- env python3 certify_coarsening.py
python3 guard.py -- env python3 certify_signs.py
python3 guard.py -- env python3 certify_uniform.py
~~~

</details>

<details>
<summary>Ridges, endpoints and exponents / 棱线、端点与指数</summary>

~~~sh
python3 guard.py -- env OPENBLAS_NUM_THREADS=1 python3 ridge_probe.py
python3 guard.py -- env python3 certify_ridges.py
python3 guard.py -- env python3 certify_acceptance.py
python3 guard.py -- python3 audit_endpoints.py
python3 guard.py -- python3 audit_polynomial.py
python3 guard.py -- python3 audit_tenth.py
python3 guard.py -- python3 audit_explicit.py
~~~

</details>

<details>
<summary>Note 52 / 第 52 篇</summary>

~~~sh
python3 guard.py -- env python3 certify_entry.py
~~~

</details>

<details>
<summary>Central and star models / 中心模型与星形模型</summary>

~~~sh
python3 guard.py -- python3 audit_three_high.py
python3 guard.py -- python3 audit_central.py
python3 guard.py -- python3 audit_vanishing_group.py
python3 guard.py -- python3 audit_star_levels.py
python3 guard.py -- env python3 certify_star_five.py
python3 guard.py -- python3 audit_star_singular.py
~~~

</details>

<details>
<summary>Notes 68–84 / 第 68–84 篇</summary>

~~~sh
python3 guard.py -- python3 audit_cover.py
python3 guard.py -- python3 audit_energy.py
python3 guard.py -- python3 audit_clusters.py
python3 guard.py -- env python3 certify_reflection.py
python3 guard.py -- env python3 certify_pair_family.py
python3 guard.py -- env OPENBLAS_NUM_THREADS=1 python3 check_boundary.py
python3 guard.py -- env OPENBLAS_NUM_THREADS=1 python3 check_balance.py
python3 guard.py -- env OPENBLAS_NUM_THREADS=1 python3 check_coarsened.py
~~~

</details>

<details>
<summary>Notes 85–100 / 第 85–100 篇</summary>

~~~sh
python3 guard.py -- env python3 certify_acceptance_average.py
python3 guard.py -- env python3 certify_regression.py
python3 guard.py -- python3 certify_three_odds.py
python3 guard.py -- python3 audit_determinants.py
python3 guard.py -- env python3 certify_spectrum.py
python3 guard.py -- env python3 certify_fourier.py
python3 guard.py -- env OPENBLAS_NUM_THREADS=1 python3 audit_three_squares.py
python3 guard.py -- env OPENBLAS_NUM_THREADS=1 python3 check_hub_flux.py
~~~

</details>

<details>
<summary>Notes 107 and 112 / 第 107、112 篇</summary>

~~~sh
python3 guard.py -- python3 audit_symmetric.py
python3 guard.py -- python3 audit_score.py
~~~

</details>

<details>
<summary>Note 130 / 第 130 篇</summary>

~~~sh
python3 guard.py -- python3 audit_transition.py
python3 guard.py -- python3 audit_conditional.py
~~~

</details>

<details>
<summary>Note 141 / 第 141 篇</summary>

~~~sh
python3 guard.py -- python3 audit_projection.py
python3 guard.py -- python3 audit_ridge.py
python3 guard.py -- python3 audit_cutoff.py
python3 guard.py -- env OPENBLAS_NUM_THREADS=1 python3 certify_weak_pair.py
~~~

</details>

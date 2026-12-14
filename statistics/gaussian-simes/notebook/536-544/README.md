# 536–544 · Joint changes of mass and direction / 同时改变质量与方向

[Reduction / 归约](536-strict-curvature.md) · [Any rank / 任意秩](542-reference-rotations.md) · [Plane / 平面](540-cycle-conditions.md) · [Checks / 复算](../../REPRODUCE.md)

**Proof draft, pending independent review / 证明草稿，待独立复核**

If there is a strict counterexample, choose the smallest number $n$ of distinct lines needed for one. Write $t_i=\alpha w_i$. Fix one line and allow each other line to rotate in its plane with that reference. The argument gives a strict counterexample where the Hessian of the rejection probability in these $n$ masses and $n-1$ angles is negative definite. Its gradient after subtracting the nominal level can be made arbitrarily small.\
若存在严格反例，取所需的最少不同直线数 $n$，记 $t_i=\alpha w_i$。固定一条参考线，允许其他方向各自在与参考线张成的平面内转动。草稿推导出仍然超标的一张表，其误报率对 $n$ 个质量及 $n-1$ 个角度的联合二阶导数矩阵严格负定，超额的一阶导数可任意接近零。

A [small linear perturbation](537-gradient-image.md) selects regular points using [local smoothness](538-regularity.md). At a single fixed level one must restrict mass changes to sum zero. In the plane the [corner formula](539-planar-curvature.md) gives necessary counts and graph conditions. A [three-line example](541-mixed-example.md) passes each separate negativity check and fails the joint one. [Note 543](543-ridge-variation.md) derives a higher-dimensional formula, checked in [one 3D example](544-ridge-check.md).\
第 537、538 篇用小线性扰动及局部光滑性选取普通点。若只考察给定的水平，质量变化总和必须为零。第 539、540 篇给出平面公式及必要的计数与连通条件。第 541 篇用三条直线说明分开核查会漏掉混合项。第 543 篇推导高维公式，第 544 篇核对一个三维算例。

These necessary conditions do not resolve the general question or the planar case.\
这些必要条件尚未解决一般问题或平面情形。

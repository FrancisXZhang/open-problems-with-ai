# 670　单跳模型和离散判定的独立计算核对

2026-12-14。以下给出 [核验脚本](../checks/audit_margin_variation.py) 的公式和范围。[输出](../results/margin-variation-audit.txt) 分两种精度，离散部分只用整数，积分部分用普通双精度浮点数。均不构成对解析论证的形式验证。

## 1　跳跃插入和最后失败前缀

直接计算 [653 式 (2)](653-weighted-time.md) 两侧的离散事件。对给定的两项原表，用整数网格上的每个时刻比较加跳后的最小余量及最后取到最小值的位置。另一路只在加跳前计算区间端点，检查加入的质量是否落在该区间内。60,750 次比较全部相同，其中 5,695 次计入，另有 1,041 次虽然通过后余量足够小，但最后实现点在所插位置之前，必须排除。网格上的事件检查不验证随机时间的密度公式。

对 [658 第 1 节](658-last-prefix.md)，用四个门槛各取 $1,3,5,7$ 和四个质量各取 $0,1,2,4$，允许并列。一路排序后依次判断每个前缀，另一路检查每个候选前缀是否恰好等于用其当前总质量选出的门槛集合，且所有后续前缀通过。65,536 次判定均吻合，其中 45,494 次有多个失败前缀，13,544 次有失败但最后的失败发生在全表之前。两类可重叠。

## 2　给定单跳位置的两条积分路线

给定 $0<p<1$，原测度 $\nu=\delta_p$，原高度 $A$，空余 $c>0$。选
$$
 F(t)=t\mathbf1_{\{t<p\}},\qquad f(t)=F(t)/t .
$$
这里 $F$ 只用来核验 [667 式 (1)](667-square-difference.md) 的恒等式，不是 [665](665-signed-directions.md) 中从单组方向重配所得的变化。原随机时间 $v$ 密度为 $f_A(v)$，通过时 $v<p$。置 $a=p-v,\ y=1-v$。此时对 $0<s<a$ 有 $t_s=s$，对 $a<s<y$ 有 $t_s=s+v$。$\Lambda_\nu$ 集中在 $p$，由 [656 第 2 节](656-curvature-jumps.md) 可知，故 $\int F^2\,d\Lambda_\nu=0$。

一路从 [667 第 3 节](667-square-difference.md) 中未合并的各项算 $2\mathcal A(F,F)$。给定 $v$ 后的贡献为
$$
 \begin{aligned}
 J_1(v)={}&\int_0^a k_c(y-s)
    \left[1+\frac{2\sqrt s}{\sqrt{2\pi}}
           \left(\frac1c-\frac c{y-s}\right)\right]\,ds\\
 &-\frac2\pi\int_a^y k_c(y-u)\,(z_u-\arctan z_u)\,du,\qquad
 z_u=\sqrt{a/(u-a)} .
 \end{aligned}
$$
其中在 $0<s<u<a$ 上，来自 $D_\nu$ 的内积分取
$\pi^{-1}\int_0^u [s(u-s)]^{-1/2}ds=1$。跨过 $a$ 时用
$\int_0^a\sqrt s\,(u-s)^{-3/2}ds=2(z_u-\arctan z_u)$。

另一路从 $S(F^2/T)-\mathcal E_\nu(f)$ 计算。平方差仅在 $s<a<u$ 时非零，给定 $v$ 后的贡献为
$$
 \begin{aligned}
 J_2(v)={}&\int_0^a\frac{k_c(y-s)}{\sqrt{2\pi s}}
          \left(H+\frac1c-\frac c{y-s}\right)ds\\
 &-\frac1\pi\int_a^y k_c(y-u)\frac{u+v}{u}\,z_u\,du .
 \end{aligned}
$$
这次使用 $\int_0^a s^{-1/2}(u-s)^{-3/2}ds=2z_u/u$。

比较的是 $\int_0^p f_A(v)J_i(v)\,dv$，不要求对每个确定的 $v$ 有 $J_1(v)=J_2(v)$。脚本对外层作 $v=p\sin^2(\pi x/2)$，内层分别作 $s=a t^2$、$u=a+(1-p)t^2$，用 80 点及 128 点 Gauss–Legendre 求积。对 $A\in\{0.4,1.2\},c\in\{0.6,1.4\},p\in\{0.2,0.5,0.85\}$ 的 12 种组合，两种点数下绝对差都小于 $10^{-7}$。误差没有区间认证。这个例子在同一处同时包含原表跳跃和试探累积函数的下降跳跃，能核查端点选取和部分系数，无法验证一般测度下的极限交换。

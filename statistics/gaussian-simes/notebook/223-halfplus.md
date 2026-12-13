# 223　任意相关矩阵下，充分小水平及 $m\le\alpha^{-101/200}$ 的精确控制

2026-12-13。局部解析证明草稿，含有限整数证书。未经过独立审查，没有完成整篇证明的形式化，也不主张首创。此结果保留了项数上限和未知的水平起点。一般双侧高斯 Simes 猜想仍未在本项目中解决。

## 1　命题与证明路线

取 $g=101/200=0.505$。草稿主张存在绝对常数 $\alpha_0>0$，对任意 $0<\alpha\le\alpha_0$，任意有限个联合中心高斯随机变量 $Z_i$，方差为 1，相关矩阵允许奇异且不限制相关符号，若正权重的和为 1，且每项 $w_i\ge\alpha^g$，则
$$
P\{\exists S\ne\varnothing:\ p_i\le\alpha w(S)\text{ 对所有 }i\in S\}\le\alpha,\qquad
p_i=2\Phi(-|Z_i|),\qquad w(S)=\sum_{i\in S}w_i .
$$
特别地对于等权检验，
$$
\boxed{m\le\alpha^{-101/200}\quad\Longrightarrow\quad
P\{\exists k:\ p_{(k)}\le k\alpha/m\}\le\alpha .}
$$
等权情形也可说，对充分大的 $m$，所有 $0<\alpha\le m^{-200/101}$ 都在这个范围内。

如果命题不成立，选取 $\alpha\downarrow0$ 的严格反例序列，在每个水平的全部合格加权系统中选项数最少的反例。合并完全重合或反号的投影不改变拒绝事件，且仍满足权重下界。因此没有这类重复。

- [217 第 1、2 节](217-standalone.md) 建立局部首次成功与中位数估计。[221](221-group-count.md) 第 1 至 4 节通过混合两个独立残差样本，把超过门槛的总质量与窄带质量比较。得到近乎重合的各组满足 $W_Cs_C\le\alpha^{1-o(1)}$。
- 221 第 5、6 节使用 [218 第 1、2 节](218-global-count.md) 的二阶矩方法。伙伴之间的相关越高，整个矩阵中能出现的此类边就越少。结果给出尚未合并时各组代表的全局计数。
- [222](222-group-loss.md) 利用相同的全局计数上界，证明若有非单点组，则将其合并至代表后新增拒绝概率严格大于损失。于是最少项反例中的组均为单点。这一步没有假设一般 Simes 不等式对低维成立。

由此有 $\mu=\max_{i\ne j}r_{ij}\le g+o(1)<0.51$。令 $\delta=1/1000$，强边为 $r_{ij}=|\rho_{ij}|\ge\delta$，记 $x_i=1+\log w_i/\log\alpha$。在原模型上有
$$
\sum_{\rm 强边}\alpha^{E_{ij}-2}\le\alpha^{-o(1)},\qquad
E_{ij}=\max(x_i,x_j)+\frac{1-r_{ij}}{1+r_{ij}}\min(x_i,x_j).
\tag{1}
$$

以下补足由 (1) 排除反例的推导。记 $a=G^{-1}(\alpha)$，$G=2\bar\Phi$。沿用 217 第 5、6 节的 $P_{ij},D,A,H,B_T$。有 $F=\alpha-D+\mathbb E H$，其中 $D=\sum_{i<j}P_{ij}$。独立时成立等号，所以只需考虑 $\mu>0$。217 式 (6) 第二式的证明只需 $0<b-rx\le(1-r)b$，因 $0.51\cdot1.3<1$ 仍成立。于是强边上有
$$
P_{ij}\ge k_\delta a^{-1}\alpha^{E_{ij}}
\ge k_\delta a^{-1} w_iw_j\alpha^{2/(1+r_{ij})}.
$$
所有边的余量非负，对 $r_{ij}\le0.02$ 的边，第一式的原证明仍有 $P_{ij}\ge k a^2\alpha^2w_iw_j r_{ij}^2$。

## 2　含强边时允许三元组奇异

[219](219-three-weights.md) 第 2 节使用的三元组最小特征值下界在 $r_{ij}\le0.51$ 时不能沿用。这里改用指数倾斜，所需结论只有该篇三个积分的幂次。仍取其中的 $x\le y\le z$ 和 $A_1,A_2,A_3,c=\sum_i A_i$。

对任意给定的三种符号，记调号后的三项为向量 $Y$，协方差为 $\Sigma$，则 $\Sigma\preceq\operatorname{diag}(1/A_i)$。对正门槛 $b_i$ 令 $\theta_i=A_i b_i$，用密度因子 $\exp(\theta^\top Y-\theta^\top\Sigma\theta/2)$ 作倾斜。在 $Y_i\ge b_i$ 全部成立的区域内因子至少为 $\exp(\sum_i A_i b_i^2/2)$。因此原概率至多为
$$
\exp\left(-\frac12\sum_i A_i b_i^2\right)
$$
乘倾斜后概率。后者不超过 1，且各一维边际方差仍为 1。上述论证也适用于奇异子阵。绝对值门槛只需对八种符号相加。对 $\alpha^{1+g}\le p\le4\alpha$，有 $G^{-1}(p)^2/2=\log(1/p)+O(\log a)$，误差一致。

- 三个单项同时成功时取 $b_i=G^{-1}(\alpha w_i)$。得到幂次 $C_1=A_1x+A_2y+A_3z$。
- 分散质量时用同一门槛 $G^{-1}(\alpha Q)$，按 217 第 6 节的乘积权重求和。得幂次至少 $C_2=(c-2)x+y+z\ge C_1$。
- 含大权重时令 $L=w_1$，三项门槛都取 $G^{-1}(4\alpha L)$。此时未达到前两项联合门槛的那项 $l$ 还须满足 $p_l\ge\alpha L$。在倾斜后，$p_l/\alpha$ 在 $[L,4L]$ 上的密度至多 $K/L$，由一维正态密度有界、$G^{-1}(4\alpha L)\ge1$ 及 $g_{\rm N}(b)=2\phi(b)\ge bG(b)$ 即得。按 217 第 6 节令 $u=p_l/\alpha-w_1-w_2$，对 $w_3/\max(u,\alpha^g)$ 积分至多损失 $K(1+\log(1/\alpha))w_3/L$。乘回尾因子，幂次至少 $C_3=(c-1)x+z$。

因此三类上界仅带来 $\alpha^{-o(1)}$ 的统一损失，所需幂次均与 219 相同。第 3、4 节的参数盒可改为权重指数上界 $1.51$、相关上界 $0.51$，其余步骤不变。此时 $A_i\ge1/2.02$，三者之和仍严格大于 1，整数下取整后也大于 1，保证 $C_3$ 的区间下界合法。用[扩大的整数证书](checks/audit_halfplus_triples.py)，[输出](results/halfplus-triples-checks.txt) 覆盖所有七种非空强边选择。16,926 个终端盒上 $\min(C_1,C_3)-B\ge1/50$，另 1,208 个终端盒与前提不相容，这里的 $B$ 是 219 式 (2)。因 (1) 保证 $E_{ij}\ge2-o(1)$，由该篇第 3 节的紧性论证可取一致正差 $1/100$。所有含强边的三元组贡献合计为 $o(D)$。

## 3　弱三元组及高阶误差

沿用 [220](220-selective-triples.md) 的证明。将其中 $g$ 换为 $101/200$，最大相关的两个分界换为 $r_0=0.02,\ r_1=0.22$。强边定义不变。这里列出所有调整后的比较。

1. 若 $0<\mu\le r_0$，取 $\theta_k=(1+(k-1)r_0)^{-1}-1/1000$，至多十五项的子阵仍有固定正谱下界。带符号比较及尾估计中分别有
$$
\begin{aligned}
3\theta_3-2-g(2-\theta_3)&=927387/2600000>0,\\
\min_{4\le k\le15}\{k\theta_k-2-g(k-\theta_k)\}&=45099/200000>0,\\
16/(1+15r_0)-16g&>2+2g,\\
16-16g&>6+2g,\qquad 16\cdot0.99-20g>2+2g .
\end{aligned}
$$
三条尾比较的最小差为 $91/100$。故 220 第 2 节排除这一情形，包括 $\mu$ 趋于零的情形。
2. 若 $\mu>r_1$，取 $c_*=3/(1+2\delta)$。由 $c_*-g-2(1+g)/(1+r_1)=44413/2037400>0$，220 第 3 节仍将所有弱三元组的总贡献控制为 $o(D)$。
3. 若 $r_0<\mu\le r_1$，用 220 式 (1) 只保留弱三元组的带符号期望。四个坐标互为弱边时取 $\nu=1/(1+3\delta)$。总和比较为 $4\nu-g(3-\nu)-2(1+g)/(1+r_0)=15373/601800>0$。若第四个坐标引入强边，令四项的最大绝对相关为 $r$，取 $\nu(r)=1/(1+2\delta+7r/4)$。最小谱下界 $1-2\delta-7r_1/4=0.613$，且 $3\nu\ge2,\ 2\nu\ge1$。有
$$
4\nu(r)-g(3-\nu(r))-2/(1+r)\ge1585079/16921400>0,
$$
因为 $(4+g)(7/4)\nu(r_1)^2>2$，差值递减，在 $r=r_1$ 取最小值。故 220 第 4 节逐对求和仍成立。

以上三种情形均给出 $F\le\alpha-D+o(D)$，与严格反例序列矛盾。由此得到第 1 节命题的推导。

## 4　可复核证据与限制

- [分数计算](checks/audit_halfplus.py) 和 [输出](results/halfplus-checks.txt) 检查 221 至本篇使用的标量常数，另在两组五项整数权重下的 159,049 个 p 值格子核对 222 中损失事件蕴含的质量和区间限制。三种分支在这些格子上都有出现。
- [整数盒证书](checks/audit_halfplus_triples.py) 和 [输出](results/halfplus-triples-checks.txt) 检查三项幂次。[逐样本分摊检查](checks/audit_selective_triples.py) 和 [输出](results/selective-triples-checks.txt) 中的有限权重格子不依赖 $g$，原有常数模块只针对 220。
- [实代数形式化文件](halfplus-lemmas.smt2) 将七个辅助不等式分别写成存在反例的实闭域判定问题。[Z3 4.13.4 输出](results/halfplus-lemmas-checks.txt) 为七行 `unsat`，即各自所编码的反例条件不可满足。它仅处理写进文件的代数约束。没有形式化概率推导或检查器本身。

~~~sh
# 从仓库根目录执行
cd statistics/gaussian-simes/notebook/checks
python3 guard.py -- python3 audit_halfplus.py
python3 guard.py -- python3 audit_halfplus_triples.py
python3 guard.py -- python3 audit_selective_triples.py
python3 guard.py -- z3 ../halfplus-lemmas.smt2
~~~

优先复核 221 第 2 至 5 节的带内转移、不同代表下对同一组的使用，222 第 2 至 4 节对任何丢失事件的分类，以及第 2 节倾斜后带权积分在奇异极限下的一致性。这个版本没有给出可数值代入的 $\alpha_0$，更没有得到固定 $5\%$ 水平下的任意项数结论。

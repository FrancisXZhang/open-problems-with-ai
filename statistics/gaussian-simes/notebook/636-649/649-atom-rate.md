# 649　邻近方向分数差的首项，及一个主项为零的例子

2026-12-14。解析证明草稿，待独立复核。设 $w=\mu(\{u,-u\})>0$，$\|u\|=1$。取 [643](643-atom-gap.md) 的 $A,c>0$、$\nu=\nu_\mu$ 和
$$
 X=\langle u,Y\rangle,\quad p=G(|X|),\quad
 Z_x=rX+\sigma W,\quad r=\langle u,x\rangle\ge0,\quad \sigma=\sqrt{1-r^2}>0 .
$$
允许事先将 $x$ 改号。$W$ 是与 $X$ 独立的标准正态，可随 $x$ 改变，可依赖其余数据。几乎必然 $A\nu(\{p\})=Aw$，因为固定 $y\ne\pm u$ 时与 $X$ 的绝对相关小于 1，双侧 p 值并列概率为零，再对 $y$ 积分。且 $L(\nu)<\infty$ 几乎必然，见 [647](647-density-positive.md)。令 $g=2\phi$。

## 1　结论

沿任意上述 $\sigma\downarrow0$ 的序列，
$$
 \boxed{\quad
 \frac{J(u)-J(x)}{\sqrt\sigma}
   =\mathbb E\!\left[
      C_\nu(p)\sqrt{\,g(|X|)\,(-\operatorname{sgn}(X)W)_+}
   \right]+o(1).
 \quad} \tag{1}
$$
这里 $C_\nu(p)$ 如 [648 式 (4)](648-atom-coefficient.md)，依赖原表，右侧期望未必与 $x$ 无关。沿同一条射线 $x=ru$ 可始终取 $W$ 为独立于全部原表的同一正态，此时期望是常数。

由 [645 式 (2)](645-split-density.md)，令 $p'=G(|Z_x|)$，分数差就是 $\mathbb E\int_p^{p'} K_\nu(t)\,dt$ 的有向积分。先看 $p'<p$ 的负贡献。按 [644 式 (4)](644-insertion-mass.md) 拆成新增质量 $s$ 的积分。在 $D$ 上，若 $m(p')\le s<m(p)$，则 $m(p')$ 的实现点 $t$ 必在 $[p',p)$。在 [648 第 1 节](648-atom-coefficient.md) 的分解中，第 0 项的质量 $v$ 必须满足
$$
 s<m(p)\le p-W_{\rm rest}(p)-v\le p-t+m(p')-v .
$$
这里 $W_{\rm rest}$ 为该篇的累计时间，区别于本篇的标准正态 $W$。于是 $v<p-p'\le |X-Z_x|$。由 $v$ 的零漂移反射式和 $|X-Z_x|$ 的正态尾界，以 $\sigma^{2/3}$ 为界分段，得到 $C e^{-b/\sigma^{2/3}}$ 的概率上界，其中 $b>0$ 只依赖 $Aw$。另有 [644 式 (3)](644-insertion-mass.md) 的 $C_A s^{2/3}$ 上界。按 [642 式 (2)](642-atom-comparison.md) 的积分法，负贡献绝对值为 $O(e^{-b/(4\sigma^{2/3})})$。

再令 $\delta=(p'-p)_+$。由 [648 式 (1)](648-atom-coefficient.md)，
$$
 \int_p^{p+\delta}K_\nu(t)\,dt
   =\sqrt\delta\,\big(C_\nu(p)+o_{\Pr}(1)\big).
$$
事实上 $\delta\to0$ 依概率，主项系数和余项都有只依赖 $A,c,Aw$ 的共同上界，$\delta=0$ 时余项取零。可沿任意子列抽出 $\delta$ 几乎必然趋零的子列使用逐点结论。又 $\delta/\sigma\le |W|+\sigma|X|$，其二阶矩有共同上界，故除以 $\sqrt\sigma$ 再取期望时余项趋零。最后用 $X\ne0$ 几乎必然和 $G$ 的可微性，
$$
 (p'-p)/\sigma+g(|X|)\operatorname{sgn}(X)W\to0
 \quad\text{依概率}.
$$
可先限制 $|X|$ 远离 0 且 $|X|,|W|$ 有界，作统一的一阶展开，再去掉限制。取正部和平方根后的差一致可积，得到 (1)。

## 2　何时有同阶的上下界

若几乎必然 $\int_{(p,1]}(t-p)^{-1/2}\,d\nu(t)<\infty$，则 $C_\nu(p)>0$ 几乎必然。令 $B=C_\nu(p)\sqrt{g(|X|)}$，可选 $b_0>0$ 使 $\Pr(B<b_0)<\bar\Phi(1)/2$。由于 $W$ 与 $X$ 独立，$\Pr(-\operatorname{sgn}(X)W\ge1)=\bar\Phi(1)$。即使 $W$ 与 $B$ 有相关，(1) 的主项仍至少为 $b_0\bar\Phi(1)/2$。于是存在依赖模型的 $c_1,c_2>0$，对所有充分小的 $\sigma$ 一致有
$$
 c_1\sqrt\sigma\le J(u)-J(x)\le c_2\sqrt\sigma .
$$
特别地，沿 $x=ru$ 的差与 $(1-r)^{1/4}$ 同阶，说明 [636 式 (3)](636-contact-time.md) 的统一幂次在一般模型上不能提高。

一个充分条件为
$$
 \int_{y\ne\pm u} (1-\langle u,y\rangle^2)^{-1/4}\,d\mu(y)<\infty. \tag{2}
$$
事实上给定 $X$，由方向 $y$ 生成的正态有标准差 $\tau=\sqrt{1-\langle u,y\rangle^2}$。在 $t>p$，其双侧 p 值的条件密度至多为 $2/(\sqrt{2\pi}\,\tau g(|X|))$。对 $t-p\le \tau$ 用此密度积分，对 $t-p>\tau$ 用 $(t-p)^{-1/2}\le\tau^{-1/2}$。得到固定 $X$ 时的上界 $C(X)\tau^{-1/2}$。再由 (2) 和非负条件期望，即得所需几乎处处有限性。

## 3　即使只有一条射线，主项也可以为零

给 $u$ 质量 $1/2$，其余 $2^{-j-1}$ 的质量给
$y_j=\sqrt{1-\tau_j^2}\,u$，其中 $j=1,2,\ldots$、$\tau_j=2^{-4j}$。给定 $X\ne0$，每个方向的私有噪声以固定正概率与 $X$ 异号且绝对值在 $[1,2]$。对充分大的 $j$，这一事件保证
$$
 0<G(|\sqrt{1-\tau_j^2}\,X+\tau_j N|)-p\le3\tau_j .
$$
这是因为正态投影的绝对值严格减小，且 $\tau_j^2|X|+2\tau_j\le3\tau_j$。于是 [648 式 (2)](648-atom-coefficient.md) 的右边积分至少为一个正常数乘 $\sum_{j\ {\rm 足够大}}2^{-j}\tau_j^{-1/2}=\infty$。故几乎必然 $C_\nu(p)=0$，由 (1) 得 $J(u)-J(x)=o(\sqrt\sigma)$。但 [643](643-atom-gap.md) 仍保证差严格为正。该例说明主项方法的局限，没有给出 Simes 反例。

## 4　复算范围

[核验程序](../checks/audit_direction_score.py)的[记录](../results/score-audit.txt)包含 [637](637-score-series.md) 的 Hermite 整系数恒等式、[639](639-two-shares.md) 的单项及二元区间、[642](642-atom-comparison.md) 的反向变化必要条件以及 [644](644-insertion-mass.md) 至 [645](645-split-density.md) 的离散最小余量和左右判定。后几项是在整数网格上的穷举。

另对给定位置 $p$、只有一个参数 $a$ 的原子模型作浮点检查。直接把
$$
 Q=\int_0^p f_a(v) k_c(1-v)\,dv
$$
的被积函数乘 $a+c+1/c-c/(1-v)$，得到 [646 式 (1)](646-density-moment.md) 的右侧。另一边将 [645](645-split-density.md) 的 $tK_\nu(t)$ 分成 $t<p$ 和 $t>p$ 两段，用正态分布函数计算段内截断卷积。12 组参数各取两种步长，差均小于 $3\cdot10^{-6}$。也比较了 $\sqrt{t-p}K_\nu(t)$ 在 $t=p+2^{-30}$ 的值和 $2f_a(p)k_c(1-p)/\sqrt{2\pi}$，相对差均小于 $0.002$。后一常数为本例中 [648 式 (4)](648-atom-coefficient.md) 的一半。这些浮点容差没有经过区间认证。程序没有验证一般极限、稀有事件概率界或猜想。

# 498　独立噪声如何改变最大得分

2026-12-14。解析证明草稿，待独立复核。接 [497](../489-497/497-fixed-noise.md)。这里研究条件平均，即该篇的 $L=\infty$。对有限次重复没有使用下述逐样本比较。

## 1　一个保持常数的正积分核

记 $G(x)=2\bar\Phi(x)$，$g(x)=2\phi(x)$，$R=g/G$，$z_p=G^{-1}(p)$。固定任意非负实数表 $x_i$，正权重 $w_i$ 合计 1。令
$$
 H(t)=\sum_i w_i\mathbf1_{\{x_i\ge t\}}/G(t),\quad
 f_b(s,x)=\Pr\{|bx+\sigma N|\ge s\},\quad \sigma=\sqrt{1-b^2},
 \quad B_b(s)=\frac{\sum_i w_i f_b(s,x_i)}{G(s)}
$$
其中 $N$ 为标准正态，$s,t\ge0$ 都用投影门槛，$0<b<1$。有
$$
 B_b(s)=\int_{[0,\infty)} H(t)\,K_b(s,dt),\quad
 K_b(s,dt)=\frac{G(s/\sigma)}{G(s)}\delta_0(dt)+
 \frac{G(t)}{G(s)}\partial_t f_b(s,t)\,dt . \tag{1}
$$
这是对 $x$ 从 0 积分再求和。导数是
$$
 \frac b\sigma\left[\phi((s-bt)/\sigma)-\phi((s+bt)/\sigma)\right]\ge0 .
$$
将 $x$ 按 $|N'|$ 取平均，$N'$ 为另一个独立标准正态，则对应的 $H$ 恒等于 1，加噪后双侧尾仍是 $G$。故核的总质量是 1。推导适用于任意概率分布，积分非负。先加噪系数 $b$，再用 $c$，两次独立残差合成一次系数 $bc$，故 $B_{bc}=K_c B_b$。

写 $M_b=\sup_{s\ge0}B_b(s)$，$B_1=H$。对于有限表，$B_b$ 连续，因 $\sigma<1$，在无穷远趋零。于是
$$
 1\le M_{bc}\le M_b\le M_1 .
$$
只要等号右边大于 1，该步比较就是严格的。若左侧也大于 1，其最大值在有限正门槛处取得，(1) 中原点的正质量乘的是 1。特别地，
$$
 M_b\ge h>1,\ B_b(s)=M_b\quad\Longrightarrow\quad
 M_1\ge h+(h-1)\frac{G(s/\sigma)}{G(s)-G(s/\sigma)} .
$$
门槛可以很大，因而这里的增量没有统一正下界。

## 2　反向比较只需放大原样本

现在 $x_i=|\langle a_i,Y\rangle|$，$a_i$ 为任意有限维单位向量，$Y$ 为标准高斯。设 $0<\alpha\le\alpha_+<1$，$a=z_{\alpha_+}$，$h=1/\alpha$。给定 $v>0$ 令
$$
 \epsilon=\bar\Phi(v),\quad
 \ell=-\log(1-\epsilon)<-\log\alpha_+,\quad
 \lambda=\frac1b\left(1+\frac{\sigma v+\ell/R(0)}a\right).
$$
有同一水平的事件包含
$$
 \{M_1(Y/\lambda)\ge h\}\ \subseteq\
 \{M_b(Y)\ge h\}\ \subseteq\ \{M_1(Y)\ge h\}. \tag{2}
$$
事实上左侧有非空见证 $S$，$p=\alpha w(S)$，则 $x_i\ge\lambda z_p$ 对 $i\in S$ 成立。因 $R$ 不减，$z_{(1-\epsilon)p}\le z_p+\ell/R(0)$。故每个此类分量在新门槛 $z_{(1-\epsilon)p}$ 的条件过线概率至少 $1-\epsilon$，相加即证。第二个包含由 (1) 得到。

记 $F_b(\alpha)=\Pr(M_b\ge1/\alpha)$，原表 $F_1=F$。按原向量张成空间取维数 $d$。对缩放高斯密度求导如 497 式 (8)，得到
$$
 0\le F(\alpha)-F_b(\alpha)\le\sqrt{2d}\log\lambda . \tag{3}
$$
取 $\sigma\downarrow0$，$v=\sqrt{2\log(1/\sigma)}$，界为 $O_{\alpha_+}(\sqrt d\,\sigma\sqrt{\log(1/\sigma)})$，任意权重、任意检验数通用。即使 $d$ 增长，只要 $d\sigma^2\log(1/\sigma)\to0$ 也可用。

## 3　对寻找反例的意义

在 (2) 的事件之间，严格违反原不等式的固定有限表一定在所有充分小的噪声下仍违反。若已能证明某张表在一个正噪声下严格违反，(1) 立即给出同一张原表的反例。相反，验证一个正噪声的上界只能结合 (3) 得到原表的近似界。第 [499](499-noise-loss.md) 篇说明固定有限表上这个误差的量级通常无法改进。

# 526　合并回退与逆像计数

2026-12-14。局部证明草稿，待独立复核。证明 [521](521-unrestricted-comparison.md) 式 (2)。沿用 [522](522-marginal-scale.md) 至 [525](525-inverse-count.md) 的参数和记号。

## 1　每个保留点分配一个回退区间

对固定排列 $\sigma$，记最终保留事件为 $\mathcal E_\sigma$。固定
$$
 c=\tfrac12\min\{b c_*,k\omega\}>0 .
$$
在保留事件上，$t\ge b c_*m$，而对每个 $0<v<c m$，由 524 式 (2) 和 523 第 3 节，
$$
 0\le\psi_T(Y_v)\le v<k\omega m\le kR(Y_v).
$$
即回退后的 $Y_v$ 落在 $K_T$ 内。把每点的贡献写成
$$
 \mathbf1_{\mathcal E_\sigma}(T,B,Y)
   \frac{1}{c\,m(Y)}\int_0^{c m(Y)}dv . \tag{1}
$$
只在保留事件上使用该公式，其余位置贡献置零。$m(Y)$ 可以任意小。

## 2　高斯积分

固定 $T$。在 $H_T$ 内用方向 $\theta$ 和对数半径参数 $t$，正交补用 $U$。写
$$
 Y=R_T(\theta)e^t\theta+U,\qquad
 d\Pr_Y=d\theta\, w_\theta(t)\,dt\,d\mu(U)
$$
其中 $d\theta$ 为均匀概率，$\mu$ 为正交补标准高斯。$H_T$ 的维数 $p$ 在 1 和 $n$ 之间。一维时方向只有正负两点。由 [514](../512-520/514-radial-gaps.md) 式 (2)，当 $0<v<t\le\gamma$ 时
$$
 w_\theta(t)\le e^{p\gamma} w_\theta(v).
$$

将 (1) 对 $Y$ 积分。对固定 $T,B,\theta,t,v$，在 $H_T^\perp$ 上令 $U'$ 为 $U$ 在 $H_{TB}\cap H_T^\perp$ 的分量乘以 $e^{v-t}$，其余分量不动。缩放维数 $q\le n$。换元后原高斯测度相对 $d\mu(U')$ 的密度为
$$
 e^{q(t-v)}\exp\{-(\|U\|^2-\|U'\|^2)/2\}\le e^{n\gamma}.
$$
因此新的点 $Y'=R_T(\theta)e^v\theta+U'$ 就是 $Y_v$，原点由 525 第 2 节的 $Y^B$ 给出。指示函数保留 $0<v<c m(Y^B)$ 等所有原始限制。换元没有对依赖数据的区间长度求导。

用非负积分交换次序。对于给定的 $T,\theta,v,U',t$，由 525 式 (2)，所有可用 $B$ 的带权和至多为 $nJ$。于是
$$
 \begin{aligned}
 \Pr(\mathcal E_\sigma)
 &\le \frac{e^{2n\gamma}}c\,\mathbb E_{T,Y'}
 \left[
 \mathbf1_{K_T(Y')}\int_0^\gamma
 \sum_{B\text{ 可用}}\frac{\pi(B)}{m(Y^B)}\,dt
 \right]\\
 &\le \frac{e^{2n\gamma}nJ\gamma}{c}\Pr(K_T).
 \end{aligned} \tag{2}
$$
第一行的内和还要求 $v<t$，不满足时按零处理。整个过程只对有限维标准高斯的正交分量换元，不要求任何代表相关阵可逆。

## 3　合并与常数顺序

由 523 式 (2) 以及各步的删除量，
$$
 \begin{aligned}
 L\le {}&o(D)+C_b' kD/\beta\\
 &+\frac{N}{\beta c_*}\left[
 \left(e^{n-A/4}+2n\omega+\frac{n C_A}{J}\right)D
 +\frac{e^{2n\gamma}nJ\gamma}{c}(P+C D)\right].
 \end{aligned}
$$
这里用了 522 式 (1)。$o(D)$ 包括固定 $\omega$ 后的 $O(\omega^{-1}e^{-c'/\Delta^2})D$。$C_A$ 可对 $0<\gamma\le1/2$ 一致取定。

先固定 522 给出的 $b,\beta$ 和 523 的 $c_*$。给定目标 $\epsilon>0$，依次取 $k$ 小、$A$ 大、$\omega$ 小、$J$ 大，分别压低上式对应的四项。此时 $c$ 已固定。再取 $\gamma$ 足够小，满足 524 的 $2\sqrt{A\gamma}<a'/2$ 并压低最后的积分项。最后令 $\Delta$ 足够小，控制所有 $o(D)$。这就得到 $L\le\epsilon(P+D)$。按 521 第 3 节即得
$$
 \boxed{\quad F+(1-\eta)D\le\bar F.\quad}
$$
所有选择都与总项数、整体秩、最小单项权重和组间相关无关。该结论只将误报概率转移给代表系统，仍未得到一般情形下的 $\bar F\le\alpha$。

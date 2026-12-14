# 619　用两个接近 1 的门槛控制极小余量

2026-12-14。解析证明草稿，待独立复核。补充 [618](618-growing-core.md) 的零端点。仍用 $k/\sqrt m\to A\in(0,\infty)$，$\delta_m\sqrt m\to c\ge0$，单项质量简记为 $t=\alpha_m/m$。原项 p 值个个均匀，与辅助映射独立。

## 1　条件及结论

假设有常数 $C$ 与 $1/2<\gamma\le1$ 使所有充分大的 $m$ 以及 $0<r\le s\le1/2$ 都有
$$
 \frac1{k(k-1)}\sum_{i\ne j\le k}
 \Pr(p_i>1-r,\ p_j>1-s)\le C r s^\gamma . \tag{1}
$$
则即使 $c=0$，[618 式 (1)](618-growing-core.md) 也有完整的极限等式，且极限有限。

对双侧高斯，只要 $\sigma_{ij}=\sqrt{1-\rho_{ij}^2}$ 满足
$$
 \sup_m\frac1{k(k-1)}\sum_{i\ne j\le k}\sigma_{ij}^{-\gamma}<\infty
$$
即可，有限个初始模型可略去。的确，$p_j>1-s$ 要求 $|Z_j|<z_{1-s}\le C s$。给定 $Z_i$ 后，条件正态密度至多 $1/(\sqrt{2\pi}\sigma_{ij})$，故条件概率至多 $\min(1,Cs/\sigma_{ij})\le C'(s/\sigma_{ij})^\gamma$。此条件允许整体相关矩阵奇异，但不允许其中有完全重合的一对。固定噪声的 [606 第 4 节](../603-606/606-sparse-diagonal.md) 满足这个条件。

## 2　给定全部原项收到多少标签

记 $L=\sum_{i=1}^k N_i$，$Y=1-tL$，$V_i=tN_i$。取 $Y=y\le1/16$，于是 $L=l\ge m/2$。以下常数可依赖 $A$ 及 (1) 的常数。对充分大的 $m$ 以及 $0<u,v\le1$ 有
$$
 \begin{aligned}
 \mathbb E[\min(u,V_i)\mid L=l]&\le C\sqrt{tu},\\
 \mathbb E[\min(u,V_i)\min(v,V_j)\mid L=l]&\le Ct\sqrt{uv}\quad(i\ne j). \tag{2}
 \end{aligned}
$$

给定被全部原项收到的确切名单，名单内的 $l-k$ 个箭头等概率独立指向这 $l$ 个标签，再条件于内部无环。外部只能指向外部或空根。已知名单前后的内部计数分布相同。无环概率为 $k/l$。若再给定某 $h=1,2$ 个根收到的确切名单，合计收到 $a$ 个标签，则无环的条件概率为 $(k-h)/(l-a)$。这里 $m$ 足够大，$k>2$。因此在 $a\le l/2$ 时，条件于无环的密度比至多 2。

对内部**未条件化**的映射可用 [609](../607-614/609-basin-sizes.md) 的尾界，等概率 $1/l$ 对应空根质量为零，证明没有改变。于是单项截断期望至多 $C\sqrt{tu}$，先给定一份名单再揭示另一份，乘积期望至多 $Ct\sqrt{uv}$。上述密度比处理了第一行 $N_i\le l/2$ 和第二行 $N_i+N_j\le l/2$ 的部分。

其余部分用标签交换性。$N_i>l/2$ 的概率至多 $1/k$，所以第一行额外贡献至多 $u/k\le C\sqrt{tu}$。若 $N_i+N_j>l/2$，则至少一个超过 $l/4$。固定 $j$，对其余 $k-1$ 个 $i$ 平均，$N_i>l/4$ 的部分贡献至多 $4u\,\mathbb E[\min(v,V_j)\mid L=l]/(k-1)$，因为逐样本至多四个这样的 $i$。这至多是 $Ct\sqrt{uv}$，对 $j$ 超过 $l/4$ 也同样处理。这里使用 $k\sqrt t\to A>0$。

## 3　接受要求两段尾部都收到质量

写 $E_m$ 为 [618](618-growing-core.md) 的随机质量接受事件。若其成立，则每个 $y<u<1$ 均须满足
$$
 \sum_{p_i>1-u}V_i>u-y ,
$$
因为另一侧质量严格小于 $1-u$。选
$$
 r=2y,\qquad s=\sqrt{\max(y,t)} .
$$
对充分大的 $m$ 有 $r\le s\le1/2$。所以在 $E_m$ 上，对 $u=r,s$ 都有
$$
 \sum_i\mathbf1_{\{p_i>1-u\}}\min(u,V_i)\ge u/2 .
$$
将两条不等式相乘，对 $L=l$ 取条件期望，再除以 $rs/4$。对角项用边际概率 $r$ 和 $\min(r,V_i)\le r$，其余项用 (1)、(2)，得到
$$
 \Pr(E_m\mid L=l)
 \le C k\sqrt t\,r/\sqrt s+C k^2t\,\sqrt r\,s^{\gamma-1/2}. \tag{3}
$$

若 $y\ge t$，上式至多 $C y^{1/2+\epsilon}$，$\epsilon=(\gamma-1/2)/2>0$。若 $y<t$，还应在非对角项用确定性上界 $\min(r,V_i)\le r$，只对 $\min(s,V_j)$ 用 (2)。非对角部分于是至多 $Ck^2\sqrt t\, r s^{\gamma-1/2}\le C y t^{-1/2+\epsilon}$。对角部分同样满足此界。综上
$$
 \mathbb E[\mathbf1_{E_m}/Y\mid Y=y]\le C\max(y,t)^{-1/2+\epsilon}. \tag{4}
$$

## 4　把所有可能的余量加起来

令 $j=m-l$，则 $y=\delta_m+jt$。把 $k$ 个原项合并成一个根，由 [615 式 (1)](615-critical-density.md) 得
$$
 \Pr(L=l)=\frac{k}{l}\binom{m-k}j y^j(1-y)^{m-k-j}
 \le\frac C{\sqrt{m(j+1)}}\qquad(y\le1/16).
$$
最后一步用 $k/l\le C/\sqrt m$，以及在成功概率 $j/(m-k)$ 处取二项点概率的最大值，再用 Stirling 界。$j=0$ 直接取 1。此处 $j\le m/8$ 对充分大的 $m$ 成立。

因 $\max(y,t)\ge c_0(j+1)/m$，由 (4) 可得 $0<\eta\le1/16$ 时
$$
 \mathbb E[\mathbf1_{E_m}\mathbf1_{\{Y\le\eta\}}/Y]
 \le C m^{-\epsilon}\sum_{0\le j\le2m\eta}(j+1)^{-1+\epsilon}
 \le C(\eta+1/m)^\epsilon .
$$
这包含 $\delta_m$ 比 $1/m$ 小任意多个数量级的情形。结合 [618 式 (4)](618-growing-core.md) 先取 $m$ 极限再去掉截断，证明结论。

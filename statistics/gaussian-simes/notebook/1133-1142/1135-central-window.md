# 1135　中心附近的过渡区如何补回小组单独拒绝的概率

2026-12-15。解析证明草稿，待独立复核。使用 [1133](1133-first-failure.md) 的轨迹引理与 [1134](1134-central-paths.md) 的设定。小组的权重 $w$ 由 $\beta=\alpha w$ 给出，大组的所有 p 值相同，代表为 $X$。目标是同时处理 $a\to0,\ b\to\infty$，即 $\alpha\to1,\ w\to0$。

## 1　过渡区中的不拒绝

写 $t_0=\alpha-\beta=G(c)$，$z(T)=G^{-1}(\alpha-\beta T)$。因 $t_0\to1$，$c\to0$。记 $F$ 为两组检验拒绝事件，$D=1-\alpha$。本篇证明
$$
  \boxed{\Pr(F^c,\ a\le|X|<c)
           \ge\beta D\left[1+c_1R_2-C\beta(R_2+W)\right],}
  \qquad R_2=\sum_i\omega_i r_i^2 .                                \tag{1}
$$
$W$ 使用去掉 $X$ 后的组内差异，常数只依赖 $h$。先按 $X$ 的符号同时翻转使 $X=x>0$，沿用翻转后的 $Y_i$ 记号，条件密度为
$$
      f_{i,x}(s)=\phi((s-r_i x)/\sigma_i)/\sigma_i .
$$
在过渡区内 $x=z(T)$。固定一行 $i$ 和 $Y_i=s\in(-a,a)$ 后，全体变量有投影表示
$$
  Y_j(T)=k_{ij}s+e_{ij} z(T)+H_{ij},\qquad
  k_{ij}=\frac{\sigma_j\rho'_{ij}}{\sigma_i},\qquad
  e_{ij}=r_j-k_{ij}r_i .
$$
这里 $H_{ij}$ 是标准差为 $\sigma_j d_{ij}$ 的中心高斯残差，对固定的 $i$，整行残差的分布与 $s,x$ 无关。可用同一行残差生成所有 $T$ 对应的路径。第 $i$ 个成员始终等于 $s$。由组内集中及 $|r_i|\le h<1$，
$$
      \max_{i,j}|e_{ij}|\to0,\qquad
      |e_{ij}|\le C(|r_i|+|r_j|),\qquad
      |k_{ij}-1|\le C(d_{ij}^2+r_i^2+r_j^2).
$$
而 $z'(T)=\beta/g(z(T))$，最大与最小导数之比趋于 1，因此 1133 式 (1) 对这些路径成立。

令 $\mathcal G, M(T),Q(T)$ 如 1133，$B_i$ 表示路径上有某个 $T$ 使小组单独成功。由该篇第 3 节的分摊，$\Pr(F^c,a\le |X|<c)$ 至少为
$$
  \beta\sum_i\omega_i\int_{-a}^a
    \mathbb E\left[\mathbf1_{B_i^c}\int_0^1
                         Q(T)f_{i,z(T)}(s)\,dT\right]ds .            \tag{2}
$$
这里各行期望只对相应的残差取。具体地，分摊前可取在 $\mathcal G$ 内且小组也未单独成功的事件。其分摊积分本来只排除当前 $T$ 有小组成功的情形，(2) 逐行再舍弃 $B_i$，所以下界方向成立。

## 2　积分代价

由 1133 式 (3)、(4)，只需从 (2) 中以 1 代替两个因子 $\mathbf1_{B_i^c},Q$ 所得基准值，扣除下列两种代价。

**某处小组单独成功。** 在整条路径上 $|k_{ij}s+e_{ij}z(T)|\le Cc$。若有某个小组成功集，门槛为 $z'\ge b$，则其中各项有 $2|H_{ij}|\ge z'$。所以
$$
  \mathbf1_{B_i}\le \beta\sum_j\omega_j
      \frac{\mathbf1_{\{2|H_{ij}|\ge b\}}}{G(2|H_{ij}|)} .
$$
由 [1124 式 (2)](../1123-1132/1124-light-reduction.md)，其期望为 $O(\beta e^{-2b^2} W_i)$，一致于 $s$。在 (2) 中用 $\sup f_{i,z(T)}(s)\le C$，总扣除量至多为 $C\beta^2 a e^{-2b^2} W$。

**密度变化。** 对 $|s|\le a$，直接求导可得
$$
    \operatorname{osc}_{T} f_{i,z(T)}(s)
        \le C\beta(|r_i|a+r_i^2 c).
$$
因为 $c-a\le C\beta$，对 $x$ 的导数为 $r_i(s-r_i x) f_{i,x}(s)/\sigma_i^2$。再按 1133 式 (4)，如果第 $j$ 个成员在某处离开中心区间，必有
$$
        a-|s|\le a|k_{ij}-1|+c|e_{ij}|+|H_{ij}| .
$$
因此
$$
 \frac1{2a}\int_{-a}^a \mathbb E|\mathcal G^c|\,ds
   \le \min\left(1,\ C\sum_j\omega_j
     \left[d_{ij}^2+r_i^2+r_j^2+
                (c(|r_i|+|r_j|)+d_{ij})/a\right]\right).
$$
对于密度振幅的 $r_i^2c$ 项用上界 1。对于 $|r_i|a$ 项用第二个上界，$a$ 抵消了分母中的 $a$，再用 $|r_i r_j|\le(r_i^2+r_j^2)/2$。所以按 $\omega_i$ 求和后，总扣除量至多 $C\beta^2 a(R_2+W)$。这一步保留了中心区间的长度，即使 $a$ 远小于 $\beta$ 也适用。

## 3　基准值与结论

对充分小的 $c$、$|s|\le a,\ a\le x\le c$，
$$
 \frac{f_{i,x}(s)+f_{i,x}(-s)}{2\phi(s)}
   =\frac1{\sigma_i}\exp\!\left(-\frac{r_i^2(s^2+x^2)}{2\sigma_i^2}\right)
                \cosh\!\left(\frac{s r_i x}{\sigma_i^2}\right)
   \ge 1+r_i^2/4 .
$$
因为 $1/\sigma_i\ge1+r_i^2/2$、$\sigma_i^2\ge1-h^2$，而 $\cosh\ge1$。故基准值至少是 $\beta D(1+R_2/4)$。合并两种代价，用 $D$ 与 $a$ 同阶即得 (1)。

当 $|X|<a$，不能有任何大组成员入选，因此不拒绝概率在此区间的贡献恰为 $D-\Pr(S,|X|<a)$。与 (1) 及 1134 式 (1) 相加，由 $\beta=o(e^{-b^2/8})$，得到某个 $c_2>0$ 使
$$
      \Pr(F^c)\ge D+c_2\beta D(M_2+e^{-b^2/8}W) .                  \tag{3}
$$
除非所有 $r_i=0$ 且去掉 $X$ 后小组内部完全重合，否则严格。由于组内已调号使相关趋于 1，例外恰对应小组内部重合且与 $X$ 独立的等号配置。

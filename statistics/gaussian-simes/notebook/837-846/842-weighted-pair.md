# 842　独立填充下保留两项质量与对数的余量

2026-12-15。解析证明草稿，待独立复核。采用 [837](837-pair-decision.md) 的加权拒绝事件。记 $G(x)=2\bar\Phi(x)$，$g=2\phi$，$z_u=G^{-1}(u)$，$L(u)=\log(e/u)$。给定正权重 $w_i$，和为 1，令 $t_i=\alpha w_i$，$L_i=L(w_i)$。本篇及后两篇取 $0<\alpha\le1/100$。

## 1　独立填充和有符号积分

指定非空指标集 $J$，其他项独立均匀，也独立于指定项。对给定的指定项数据，以 $I_t$ 表示拒绝指示。用 [603 式 (2)](../603-606/603-random-mapping.md) 的随机映射，将其他项质量分给指定项及标号 0。得到 $T_i\ge t_i$，$i\in J$，$|T|=\sum T_i\le\alpha$。有
$$
 \frac{\mathbb E_{\rm out}(1-I_t)}{1-\alpha}
   =\mathbb E_{\rm map}\frac{1-I_T}{1-|T|} . \tag{1}
$$
这是固定指定项数据的等式，见 [39 式 (2)](../001-050/39-independent.md)。若指定项按总质量为零的有限符号测度积分，两边常数项都消失。故 (1) 也给出 $I_t$ 与 $I_T$ 的有符号积分之间的等式。若按概率测度积分再减 1，得到余量除以对应未用质量的等式。

对任意 $A\subseteq J$，还可保留不同指定项的联合小量，
$$
 \mathbb E\prod_{i\in A}T_i
 \le\prod_{i\in A}\mathbb E T_i
 \le(1-\alpha)^{-|A|}\prod_{i\in A}t_i . \tag{2}
$$
确实，$T_i$ 是所有指向 $i$ 的简单路径起点质量乘路径发生指示之和，包括只含 $i$ 的路径。每个外部点独立地按初始质量抽取去向，未用质量 $1-\alpha$ 配给 0。通往不同终点的路径若共享一点便不能同时发生，否则其发生事件独立。展开乘积即得第一步。带 $k$ 个外部点的路径对期望的贡献为 $t_i$ 乘这 $k$ 个点的质量乘积，按不同的有序点列求和至多为 $t_i\alpha^k$。对 $k\ge0$ 求和得到第二步。

## 2　保留一对相关

只保留两项 $i,j$ 间的高斯相关，其绝对值为 $r$，其他项均独立，仍用全表质量检验。记拒绝概率为 $F^{ij}$。若
$$
 r\sqrt{\max(L_i,L_j)}\le 1/16,
$$
则
$$
 \boxed{\quad
 \alpha-F^{ij}\ge
 \frac{\alpha^2}{256}\,w_iw_j\max(L_i,L_j) r^2 .
 \quad} \tag{3}
$$
下面将 [35 第 2 节](../001-050/35-weighted-weak.md) 的小相关比较写成显式界。独立填充用 (1)，因此不会出现随表长衰减的因子。

固定映射结果，令 $u\ge v$ 为这两项所得质量，$p=u+v$，$b=z_p\ge1$，$\sigma=\sqrt{1-r^2}$。调号使相关非负，写
$$
 f(x)=\Pr(|rx+\sigma N|\ge b),\qquad N\sim N(0,1).
$$
与 [839 第 1 节](839-two-test-gain.md) 相同，两项余量为
$$
 \sum_{h\in\{u,v\}} h\int_0^1
           [ f(z_{yh})-f(z_{yp}) ]\,dy ,
$$
其中两项即使相等也都计入。函数 $f$ 不减。只保留 $h=v$、$3/4\le y\le1$。

由 $G(b)\ge e^{-b^2/2}/[2(1+b)]$，以及 $b\ge1$ 时 $\log(2+2b)\le 3b^2/2$，有 $L(p)\le3b^2$。当 $b\le x\le z_{3v/4}$，
$$
 x^2\le2L(v)\le 2\max(L_i,L_j)L(\alpha),\qquad rx\le \sqrt6\, b/16 .
$$
故 $r^2(b^2+x^2)\le brx$。写 $q=brx$，利用
$e^{q/2}(1-e^{-2q})\ge(1+q/2)2q/(1+2q)\ge q/2$，得到
$$
 \begin{aligned}
 f'(x)&=\frac r\sigma\phi((b-rx)/\sigma)(1-e^{-2q/\sigma^2})\\
 &\ge r\phi(b)e^{q/2}(1-e^{-2q})\ge r^2 b^2 x p/4 .
 \end{aligned}
$$
这里用 $\phi(b)\ge bp/2$。又 $z_{yv}^2-z_{yp}^2\ge\log(p/v)$，因为 $g(x)/G(x)\le 2x$ 对 $x\ge1$ 成立。积分给出两项余量至少为
$$
 \frac{r^2 b^2pv}{32}\log(p/v)
 \ \ge\ \frac{r^2uv L(v)}{224} .
$$
末步用 $L(v)=L(p)+\log(p/v)\le7b^2\log(p/v)$，其中 $p/v\ge2$。

函数 $u v\max(L(u),L(v))$ 在两个变量上均不减，因为 $xL(x)$ 在 $(0,1)$ 上不减。还原原始质量即可把 $uv L(v)$ 下界为 $\alpha^2w_iw_j\max(L_i,L_j)$。最后由 (1) 转回全表余量，系数 $(1-\alpha)/(1-p)\ge99/100$，得到 (3)。

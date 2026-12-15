# 1104　同时缩放全部代表，去掉按组集枚举的代价

2026-12-15。解析证明草稿，待独立复核。这里改写 [1100](1100-joint-crossings.md) 的边界比较，以便组数也能随水平变化。只缩放代表张成的高斯空间，维数至多为组数。

## 1　径向估计

设 $Y$ 为 $d\ge1$ 维标准高斯向量，$X_D$ 为它在若干单位向量上的投影，令 $R=\|Y\|$。另取非负随机变量 $V$ 独立于 $Y$，期望有限。给定任意由组权重定义的代表检验事件 $F^*$，所有门槛均至少为 $a>0$。给定 $0<\tau\le1$，写 $\mathcal N$ 为至少两个 $|X_D|$ 达到 $\tau a$ 的事件。对任意 $M>0,\ u\ge0$，令 $\mathcal H$ 表示以下事件。

* $\mathcal N$ 发生，$F^*$ 未发生。
* 存在 $0\le t\le1/2$，满足 $t\le M(uR+V)$，且把所有代表值同时除以 $1-t$ 后 $F^*$ 发生。

则
$$
   \boxed{\quad
     \Pr(\mathcal H)\le 2M\left[
     u\,\mathbb E(R^3\mathbf1_{\mathcal N})
           +\mathbb EV\ \mathbb E(R^2\mathbf1_{\mathcal N})\right].
          \quad}                                                       \tag{1}
$$

**证明。** 固定 $V$ 和径向方向 $\Theta=Y/R$。在该方向上 $F^*$ 等价于 $R\ge r_0$，$\mathcal N$ 等价于 $R\ge r_1$。取不到的门槛记作无穷，此时所要估计的事件为空。其余情形 $r_0>0$。定义
$$
          r_*=\max\left(r_1,\frac{r_0}2,
                     \frac{r_0(1-MV)}{1+r_0 M u}\right).
$$
$\mathcal H$ 蕴含 $r_*\le R<r_0$，因为 $R\ge r_0(1-t)\ge r_0(1-M(uR+V))$。若 $r_*\ge r_0$ 则无贡献。否则
$$
         r_0-r_*\le r_0 M(u r_*+V)\le 2 r_* M(u r_*+V).
$$
设 $f_d$ 为 $\chi_d$ 密度。由 $(s f_d(s))'=(d-s^2)f_d(s)$，
$$
       s f_d(s)\le\int_s^\infty v^2 f_d(v)\,dv .
$$
所以区间内密度至多为 $r_*^{-1}\int_{r_*}^\infty v^2 f_d(v)\,dv$。乘以区间长度，用 $u r_*+V\le u v+V$，并把积分起点降至 $r_1$。最后对方向与 $V$ 积分得到 (1)。包括 $d=1$ 时的两个方向。

## 2　高斯矩的两个代表上界

若 $k$ 个代表张成 $d\le k$ 维空间，不同代表的相关绝对值至多为固定 $h<1$，则 $a\ge1$ 时，取 $j=2,3$ 有
$$
      \mathbb E[R^j\mathbf1_{\mathcal N}]
         \le C_h k^2 (k^2+a^4)
                     \exp\left(-\frac{\tau^2 a^2}{1+h}\right).       \tag{2}
$$
这里可令 $1/2\le\tau\le1$。对每个代表对与每个符号配对，若两个带符号代表值均至少为 $\tau a$，它们的和在标准化后至少为 $v=\sqrt{2/(1+h)}\,\tau a$。以标准化的和为第一坐标 $Z$，则 $R^2=Z^2+W$，其中 $W$ 与 $Z$ 独立，$\mathbb EW^2=(d-1)(d+1)$。由 $R^j\le 1+2Z^4+2W^2$ 及
$$
       \int_v^\infty z^4\phi(z)\,dz
                  =(v^3+3v)\phi(v)+3\bar\Phi(v)
$$
即得每对的上界。按所有对和符号求和，得到 (2)。组数不足两个时左侧为零。

## 3　应用在第 1100 篇的边界上

沿用 [1099](1099-isolated-crossings.md) 的 $\eta,\tau,\sigma,U,H_j,N$。允许 $m_0$ 随 $a$ 改变，设 $L=\sum_jw_j|H_j|$。把所有 $H_j$ 投影到代表张成的空间，
$$
       H_j=\langle v_j,Y\rangle+R_j,\qquad
        L\le 3UR+V,\quad V=\sum_j w_j |R_j|,\quad
                          \mathbb EV\le3U .
$$
因为 $\|v_j\|$ 和 $\operatorname{sd}(R_j)$ 都至多为 $\operatorname{sd}(H_j)$，使用 1098 式 (2) 即可。残差向量与 $Y$ 独立。

在 $F\setminus F^*,\ N\ge2$ 上，仍以 1100 第 1 节的办法选组。当选出了非空组集时，其中每个 $|X_D|\ge z(H)-C_0L$，$C_0=2/m_0+2/m_0^2$。若 $C_0 L/a\le1/2$，同时除以 $1-C_0L/a$，这些组就都达到 $z(H)$。因而 (1) 取 $M=3C_0/a,\ u=U$ 可用，**无需固定或枚举 $H$**。代入 (2) 和 1100 式 (5)，这部分概率至多为
$$
       C_h C_0\, k^2(k^2+a^4)\,\alpha U e^{-200\eta a^2}.           \tag{3}
$$
若 $C_0L/a>1/2$，可用 $L\le3UR+V$ 与 Markov 不等式，即概率至多为
$$
      (2 C_0/a)\mathbb E[(3UR+V)\mathbf1_{\mathcal N}] .
$$
$R\le1+R^2$，而在 $\mathcal N$ 上 $R\ge\tau a\ge1$ 对充分大 $a$ 成立。于是仍适用 (3)，允许增大常数。若根本没有选出任何组，1100 式 (3) 给出 $L\ge \xi q_0$，可用相同估计，把 $2C_0/a$ 换为 $1/(\xi q_0)$。下一篇将这些因子逐项代入。

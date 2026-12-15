# 1100　多个代表同时偏大时，控制原检验额外拒绝的部分

2026-12-15。解析证明草稿，待独立复核。完全沿用 [1099](1099-isolated-crossings.md)，其中 $\eta=(1-h)^2/1000,\ \tau=1-\eta,\ B=(1+\eta)a,\ T=(1+2\eta)a$。本篇证明
$$
 \boxed{\quad
     \Pr(F\setminus F^*,\,N\ge2)\le C\alpha U e^{-100\eta a^2}.
       \quad} \tag{1}
$$
还将得到每个组单独使用时的较弱估计
$$
     \Pr(A_D\setminus A_D^*)\le C\alpha u_D e^{6\eta a^2}.           \tag{2}
$$
式 (2) 中的指数为正，后面将结合另一个独立方向的尾概率使用。

## 1　成功但代表未成功

记 $H_j=Z_j-X_{D(j)}$，$L=\sum_j w_j |H_j|$。若 $F^*$ 未发生，所有 $|X_D|<b_D$。若存在成功集 $S$ 的门槛 $z=z(w(S))>T$，则对其每个成员
$$
          |H_j|\ge z-(1+\eta/4)a\ge\eta z/4 .
$$
1099 式 (4) 取 $R_j=H_j$，该事件概率至多为 $C\alpha U e^{-10a^2}$。下文只需考虑 $a\le z\le T$，此时 $q=w(S)\ge q_0$。

取 $\xi=m_0/(2\lambda(a))$，把满足 $|X_D|\ge z-\xi$ 的组全部选出，组集记为 $\mathcal D$。若没有组选出，则
$$
                     L\ge \xi q_0 .                                   \tag{3}
$$
因为成功集的全部成员都有 $|H_j|\ge \xi$。若有组选出，记 $H=\sum_{D\in\mathcal D}g_D,\ p_D=w(S\cap D)/g_D$。则
$$
              |X_D|\ge z-2\xi(1-p_D)-2L/m_0
                                    \quad(D\in\mathcal D).
$$
当 $p_D\le1/2$ 时用选组条件即可，否则在 $S\cap D$ 上平均 $|X_D|\ge z-|H_j|$。设 $J=\sum_{D\in\mathcal D}g_D(1-p_D)$，其余组对 $S$ 的贡献为 $P=q-H+J\le L/\xi$。由 $-z'(v)=\alpha/g(z(v))$ 在 $(0,1]$ 上至少为 $1/\lambda(a)$，在 $[H,1]$ 上至多为 $1/(m_0\lambda(a))$，得到
$$
        z(q)\ge z(H)+J/\lambda(a)-P/(m_0\lambda(a)).
$$
分别按 $q\le H$ 和 $q>H$ 积分即可，与 [1093 式 (2)](../1093-1097/1093-group-means.md) 相同。利用 $2\xi(1-p_D)\le J/\lambda(a)$，所有选中组均有 $|X_D|\ge z(H)-C_0L$，其中 $C_0=2/m_0+2/m_0^2$。代表未成功，所以至少一个选中组满足
$$
                 z(H)-C_0 L\le |X_D|<z(H).                           \tag{4}
$$
这里 $H$ 只取至多 $2^k-1$ 个可能值。$k\le1/m_0$ 是关键条件。

## 2　两个大代表提供的尾概率

固定不同的组 $D,E$，对 $X_D=x,X_E=y$ 的联合密度，在 $\tau a\le |x|,|y|\le B$ 上有上界
$$
           C\exp\left(-\frac{\tau^2a^2}{1+h}\right)
                  \le C a\alpha e^{-200\eta a^2}.                  \tag{5}
$$
因为其协方差矩阵的特征值位于 $[1-h,1+h]$，
$$
        \frac{\tau^2}{1+h}-\frac12
         \ge\frac{1-h}{4}-2\eta\ge 200\eta.
$$
再用 $g(a)=\lambda(a)\alpha\le 2a\alpha$。向这两个代表投影，各 $H_j$ 可写成
$$
           H_j=d_j x+f_j y+R_j,\qquad
           |d_j|+|f_j|\le C\operatorname{sd}(H_j).
$$
这是由二维协方差逆阵的范数界和 Cauchy–Schwarz 不等式得到。残差向量与二代表独立。在上述区域中 $L$ 有与代表无关的上界
$$
        L'=C B\sum_jw_j\operatorname{sd}(H_j)+\sum_j w_j|R_j|,
                              \qquad \mathbb E L'\le C a U .      \tag{6}
$$
只在此处需要一对代表的联合密度，无须整个向量有密度。

由 (3) 或 $L\ge\eta a/C_0$ 时，任取一对达到 $\tau a$ 的代表。对固定的一对，条件于残差后应用 (5)、面积上界 $4B^2$ 和 Markov 不等式。这两种情形的概率之和至多为
$$
       C a\alpha e^{-200\eta a^2} B^2
             \big((\xi q_0)^{-1}+C_0/(\eta a)\big)\mathbb E L' .
$$
这里取所有代表未拒绝带来的 $|X_D|<b_D\le B$。由 $\xi^{-1}\le C a$（$\xi$ 是第 1 节的长度）及 $q_0^{-1}\le C\exp(3\eta a^2)$，上式至多为 $C\alpha U\exp(-100\eta a^2)$，用到了固定次数多项式被指数余量吸收。

其余情形由 (4) 给出的代表自身至少为 $\tau a$，可将它和另一个达到 $\tau a$ 的代表配对。固定残差和 $H$，(4) 把第一个坐标限制在总长度至多 $2 C_0 L'$ 的区间并中，第二个坐标长度至多 $2B$。由 (5)、(6) 同样得到所需界。按代表对与组集相加，证明 (1)。

## 3　单组的偏差

对 $A_D\setminus A_D^*$，只在组 $D$ 中使用第 1 节，权重仍取 $w_j$，不重新归一化。此时 $L$ 的和只计组 $D$，唯一可能的非空组集对应 $H=g_D$，且 $|X_D|< b_D$。若 $|X_D|<\tau a$，则每个成功成员都有 $|H_j|\ge z-\tau a\ge \eta z$，仍用 1099 式 (4)。$z>T$ 的情形也由该式控制。

在 $\tau a\le|X_D|\le b_D$，密度至多为 $C a\alpha\exp(\eta a^2)$。仅向 $X_D$ 投影即可得到类似 (6) 的上界，期望至多为 $C a u_D$。对 (3) 取总长度 $2B$ 乘 Markov 上界 $\mathbb E L'/(\xi q_0)$，对 (4) 取总长度上界的期望 $2C_0\mathbb E L'$。乘上密度上界后，用 $q_0^{-1}\le C\exp(3\eta a^2)$ 并吸收多项式因子，证明 (2)。

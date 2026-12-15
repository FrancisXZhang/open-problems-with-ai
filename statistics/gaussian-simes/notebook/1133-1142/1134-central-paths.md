# 1134　中心区间缩到零时，小组单独成功的上界

2026-12-15。解析证明草稿，待独立复核。使用 [1123](../1123-1132/1123-strip-paths.md) 的路径方法，需更换该篇用到条带半宽正下界的部分。另行处理反号成员。

## 1　设定

令 $a\downarrow0,\ b\to\infty,\ \alpha=G(a),\ D=1-\alpha,\ \beta=G(b)$，两极限速度任意。取联合标准高斯边际 $X,Y_1,\ldots,Y_n$，小组为所有 $Y_i$，组内已调号，$\rho_{ij}=\operatorname{Corr}(Y_i,Y_j)$ 一致趋于 1。要求 $|r_i|=|\operatorname{Corr}(X,Y_i)|\le h<1$，$h$ 固定。写 $\sigma_i=\sqrt{1-r_i^2}$。以下权重 $\omega_i>0$ 归一化为 1。

定义去掉 $X$ 后并标准化的变量 $V_i=(Y_i-r_i X)/\sigma_i$，记 $\rho'_{ij}=\operatorname{Corr}(V_i,V_j)$。因为 $\sigma_i$ 有正下界，$\rho'_{ij}$ 一致趋于 1。令
$$
 d_{ij}=\sqrt{1-(\rho'_{ij})^2},\qquad
 W_i=\sum_j\omega_j d_{ij},\quad W=\sum_i\omega_iW_i,\qquad
 M_2=\sum_i\omega_i\min(1,b^2r_i^2).
$$
注意 $W$ 在此度量的是**去掉 $X$ 后**的组内差异。令 $S$ 表示小组在水平 $\beta$ 下成功，允许入选项符号混合。本篇证明对于充分靠后的项，存在只依赖 $h$ 的 $c_0>0$ 使
$$
 \boxed{\Pr(S,|X|<a)\le\beta D(1-c_0 M_2-c_0 e^{-b^2/8} W).}         \tag{1}
$$

## 2　边际损失

给定 $Y_i=y$，$p_i(y)=\Pr(|X|<a\mid Y_i=y)=\Pr(|N(r_i y,\sigma_i^2)|<a)$。写 $A_i=\Pr(|X|<a\mid |Y_i|\ge b)$。则
$$
         D-A_i\ge c_1D\min(1,b^2r_i^2).                             \tag{2}
$$
说明 $a$ 趋零时常数仍可统一。标准差从 1 换到 $\sigma_i$，中心区间概率的变化至多为 $C a r_i^2$，只需在区间上对正态密度求导。固定该标准差时，均值从 0 增加到 $v\ge0$，概率减少至少 $c a\min(v^2,1)$。对 $0<v\le1$，其减少量的导数为
$$
 \frac{2}{\sqrt{2\pi}\sigma_i}
   \exp\!\left(-\frac{a^2+v^2}{2\sigma_i^2}\right)
       \sinh(av/\sigma_i^2)\ge c a v.
$$
对 $v>1$ 用单调性。当 $|r_i|b\le K$（$K\ge1$ 固定）时，用 $A_i\le p_i(b)$ 并按 1123 第 5 节吸收 $C a r_i^2$ 即可。否则 $p_i(b)\le C a e^{-(K-1)^2/2}$，取 $K$ 充分大。$D$ 与 $a$ 同阶，得到 (2)。

## 3　截断后的同号余量

先只允许小组同号成功。按 1123 第 2、3 节，固定一行 $i$，以该行符号翻转，用 $y=|Y_i|$，对 $X$ 在 $(-a,a)$ 上的条件分布使用同一个分位数 $x(y)$。写
$$
      Y_j(y)=\rho_{ij} y+k_j(x(y)-r_i y)+H_j,\qquad
      k_j=(r_j-\rho_{ij}r_i)/\sigma_i^2 .
$$
有 $\operatorname{sd}H_j=\sigma_jd_{ij}$，这由给定 $X,Y_i$ 等价于给定 $X,V_i$ 得到。残差向量与分位数独立。仍有 $\max |k_j|=o(1)$，路径增量斜率至少为 $1/2$，1123 式 (4) 仍成立，其中条带半宽换为 $a$。

先看 $|r_i|b\le1$ 的行。对 $0\le y\le3b$，$p_i(y)\ge c_2D$，且截断后在 $(-a,0)$ 与 $(0,a)$ 的条件概率均至少为 $c_3>0$。因为原正态密度在整个区间有一致正下界与有限上界。故可取一个长度至少为 $c_3/2$ 的分位数区间，使 $k_j x(y)\le0$ 在整段同时成立。

对满足
$$
      h_j:=\sigma_jd_{ij}>0,\qquad h_j\ge4b|k_j r_i|                \tag{3}
$$
的成员，除上述分位数要求外，再要求 $-2h_j\le H_j\le-h_j$，联合概率有一致正下界。于是对 $b\le y\le2b$，
$$
       y-Y_j(y)\ge h_j/2,\qquad
       y-Y_j(y)\le 2b(1-\rho_{ij})+|k_j|(a+2)+2h_j=o(b)
$$
上界一致。该行的同号首次入选位置 $T$ 超过 $2b$ 的概率一致趋零。这里不能直接将未截断的尾概率除以 $D$。在 $y=2b$ 的截断路径上，$|x(y)-r_i y|\le a+2$，故给定任意分位数后，$Y_j$ 的均值至少为 $1.8b$，标准差至多为 1。未达到 $G^{-1}(\beta/2)\le1.2b$ 的权重期望趋零，用 Markov 不等式即可。

于是对满足 (3) 的成员，可以重复 1123 第 4 节中首次位置的两种情形。若已入选，门槛低于 $T$ 至少 $h_j/2$。若未入选，用上式一致的 $o(b)$ 上界的两倍作共同移动长度 $d$，这些成员可同时加入。在 $[T+d,T+d+1/b]$ 上 $p_i(y)\ge c_2 D$，其正态尾比至少为 $(1-e^{-1})e^{-b^2/8}$。所以 1123 式 (4) 中的损失满足
$$
       \mathbb E\Delta_i\ge
          c_4 D e^{-b^2/8}\sum_{j\text{ 满足 (3)}}\omega_j d_{ij}.
$$

舍去行 $|r_i|b>1$ 或列 $|r_j|b>1$ 时，损失的加权 $d_{ij}$ 总量至多为 $2M_2$。其余未满足 (3) 的对有
$$
     d_{ij}\le Cb|k_j r_i|\le Cb(r_i^2+r_j^2),
$$
包括 $d_{ij}=0$ 的情形。故它们的加权总量为 $O(M_2/b)$。这些误差都乘有 $e^{-b^2/8}$，可由 (2) 的一半吸收。得到同号情形的 (1)。

## 4　反向入选的代价

固定 $X=x,\ |x|<a$，取 $l$ 使 $W_l\le W$。沿 $V_l$ 的符号写
$$
        \operatorname{sign}(V_l)Y_j
       =\operatorname{sign}(V_l)r_j x+\sigma_j\rho'_{lj}|V_l|+L_j .
$$
固定该符号后 $L$ 与 $|V_l|$ 独立，$\operatorname{sd}L_j=\sigma_j d_{lj}$。斜率均至少为固定 $q_*>0$。若门槛为 $z\ge b$，反向入选项必有 $2|L_j|\ge z$，因 $a\to0$。删去它们的质量占比至多为
$$
           R=\beta\sum_j\omega_j\frac{\mathbf1_{\{2|L_j|\ge b\}}}{G(2|L_j|)}.
$$
由 [1124 式 (2)](../1123-1132/1124-light-reduction.md)，$\mathbb E R=O(\beta W e^{-2b^2})$。当 $R\le1/2$ 时，若原有成功集而无同号成功集，沿 $|V_l|$ 增加 $2R/(q_* b)$ 后保留项必同号成功。对固定残差，这一正向事件单调，故用有界密度和 $\Pr(R>1/2)\le2\mathbb E R$，条件代价至多为 $O(\beta W e^{-2b^2})$。再乘 $D$，可由同号余量吸收。证明 (1)。

# 1139　小组在共用区间中的密度变化

2026-12-15。解析证明草稿，待独立复核。用 [1136](1136-shared-strips.md) 至 [1138](1138-shared-weights.md) 的设定，证明小组贡献有下界
$$
 \boxed{\quad
  I_B\ge\beta D\left[1-C_h(R_2+\beta W)\right]-o(L),\qquad
         R_2=\sum_{i\in B}\omega_i r_i^2 .
       \quad}                                                       \tag{1}
$$
另有不依赖 $R_2$ 大小的 $I_B\ge c_h\beta D-o(L)$。前者用于组间相关趋于零，后者用于组间相关有非零极限。

## 1　保留整条路径

取 $i\in B,\ |s|<a$，按 1136 第 4 节积分，只取 $0\le t\le2w$。记 $f(t)=f_{i,z(t)}(s)$。在此范围 $c_h\le f(t)\le C_h$。令 $c_*=z(2w)\to0$，则
$$
       \operatorname{osc}f\le C_h w(|r_i|a+r_i^2 c_*).               \tag{2}
$$
由对 $z(t)$ 直接求导、$s_i$ 有正下界和 $z(2w)-a\le4w$ 得出。

只保留 $a-|s|>2E_*$ 且整段无 $\mathcal H$ 的路径。于是在整段上 $i$ 激活，可以使用 1138 式 (3)。对每个 $i$，坏路径的概率沿 $s$ 积分至多为
$$
    C_h e^{-c_h/\epsilon^2}L+C_h a(V+\beta e^{-2b^2}W_i).            \tag{3}
$$
第一项由 1137 式 (4) 得到，因为固定 $K$ 后 $E_*$ 与 $s$ 无关，$a-|s|\le2E_*$ 的长度至多为 $4E_*$。第二项用 1137 式 (3)。在 1136 式 (4) 中，$i\in B$ 时乘子是 $\beta\omega_i$。故只要每行扣除的是坏路径概率乘一个固定常数，则总扣除量至多为
$$
           o(L)+O(\beta^2 D e^{-2b^2}W)
$$
由 $aV=o(L)$、$a\asymp D$ 和 $\beta\to0$ 得出。对保留路径用 1138 式 (3) 中的 $1/2$ 和 $f\ge c_h$，即得本篇所称第二个下界，因为 $W\le1$。

## 2　与均匀积分比较

对于保留路径，用 $q_i$ 如 1138，$J(t)=\mathbf1_{\{0\le t\le w\}}/w$。由 1138 式 (3)，在 $q_i-J$ 的积分中加减 $\min f$ 得
$$
 \int_0^{2w} q_i f\,dt
  \ge \int_0^{2w} Jf\,dt - C_h(r_i^2+L)
           -(\operatorname{osc}f)\int_0^w(1/w-q_i(t))_+\,dt .        \tag{4}
$$
$\int Jf$ 有一致上界 $C_h$，所以丢弃整条坏路径只需扣除第 1 节的代价。在 $\mathcal G$ 上 $q_i(t)\ge1/(w+P_A(t))$，有
$$
    \int_0^w (1/w-q_i(t))_+\,dt
      \le \frac{|\mathcal G^c\cap[0,w]|}{w}
                 +\frac1{w^2}\int_0^w P_A(t)\,dt .                \tag{5}
$$
下面两种扣除均可先在保留路径上求上界，再用全部 $K$ 对非负上界求期望。

**大组在分母中占用的部分。** 对 $j\in A$，给定第 $i$ 行后，$\bar U_j(t)$ 作为 $z(t)$ 的仿射函数，斜率 $r_j-l_jr_i/s_i$ 最终至少 $1/2$，因为 $|l_j|\le s_j$ 一致趋零。因此 $|\bar U_j(t)|<a$ 的时间长度至多为 $4a$。同时 $\bar U_j(0)\ge a-C_hs_j-|K_j|$，所以这段长度也至多为 $2(C_hs_j+|K_j|)$。任何激活时间均满足该绝对值限制。求和得
$$
       \mathbb E_K\int_0^w P_A(t)\,dt\le C_h L .
$$
因 (2) 的振幅至多 $C_h w$，对 $s\in(-a,a)$ 积分、乘 $\beta\omega_i$ 再相加后，(5) 的第二项造成的代价至多为 $C_h(\beta/w)aL=o(L)$。

**$\mathcal G$ 失效的部分。** 若 $t\in[0,w]$ 失效，存在 $m\le t$ 使 $N_m(t)\le m$。故小组内 $|U_j^*(t)|<a$ 的原权重至多为 $t$，得到
$$
    |\mathcal G^c\cap[0,w]|/w
        \le \sum_{j\in B}\omega_j
             \mathbf1_{\{\sup_{0\le t\le w}|U_j^*(t)|\ge a\}}.       \tag{6}
$$
这是因为每个失效的 $t$ 都有 $1-t/w$ 不超过右侧。用 [1135](1135-central-window.md) 第 1 节的系数，
$$
     U_j^*(t)=k_{ij}s+e_{ij}z(t)+K_j-r_j E(t),\quad
     |k_{ij}-1|\le C_h(d_{ij}^2+r_i^2+r_j^2),\quad
     |e_{ij}|\le C_h(|r_i|+|r_j|).
$$
其中 $k_{ij}=s_j\rho'_{ij}/s_i,\ e_{ij}=r_j-k_{ij}r_i$。因此 (6) 的指示事件要求
$$
         a-|s|\le a|k_{ij}-1|+c_*|e_{ij}|+|K_j|+E_* .
$$
$\operatorname{sd}K_j=s_jd_{ij}$，右侧与 $s$ 无关。记 $P$ 为 (6) 的左侧，则
$$
   \frac1{2a}\int_{-a}^a\mathbb E_K P\,ds
   \le\min\left(1,\ C_h\sum_{j\in B}\omega_j
       \left[d_{ij}^2+r_i^2+r_j^2+
       \frac{c_*(|r_i|+|r_j|)+d_{ij}+L}{a}\right]\right).           \tag{7}
$$
如 1135 第 2 节，对 (2) 的 $r_i^2 c_*$ 项用上界 1，对 $|r_i|a$ 项用另一个上界。用 $|r_i r_j|\le(r_i^2+r_j^2)/2$，求和后得这一项在 $I_B$ 中的代价至多为
$$
          C_h \beta a w(R_2+W+L).
$$

## 3　合并

对 (4) 的第一项，先对 $s\in(-a,a)$ 积分。由 1135 第 3 节的对称密度比较，当 $a,c_*$ 充分小时，
$$
         \int_{-a}^a\int_0^{2w}J(t) f_{i,z(t)}(s)\,dt\,ds\ge D .
$$
第二项乘 $\beta\omega_i$ 并对 $s$ 积分求和，代价至多 $C_h\beta a(R_2+L)$。与第 1、2 节的其余代价相加，用 $a\asymp D,\ w\asymp\beta$，即得 (1)。所有出现 $1/w$ 和 $1/a$ 的放大量在积分后都有对应的消去因子。

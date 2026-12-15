# 1144　高水平时核心给出的限制与第一类组员的贡献

2026-12-15。解析证明草稿，待独立复核。沿用 [1143](1143-exterior-cutoffs.md) 的设定。设 $a\to0$，组内调号后两两均方距离的最大值趋于零，组外各项与组内各项的相关绝对值至多为固定 $h_0<1$。两项间的均方距离指差的标准差。

## 1　有一个核心

先假定存在子集 $C\subseteq A$，组内权重至少 $3/4$，其中两两距离至多为 $\epsilon a$。$\epsilon$ 是待定的充分小的正常数。用该核心的加权均值除以标准差作 $X$。以 $X$ 的符号一起翻转，记观测为
$$
 Z_i=r_i x+R_i,\qquad Y_j=r_j x+R_j,\qquad s_l=\operatorname{sd} R_l,\qquad
 V=\sum_{i\in A}\pi_i s_i^2 .
$$
此处 $x=|X|$，残差向量与 $x$ 独立，分布同原高斯正交残差，$r_l$ 为原相关。$A$ 内一致有 $r_i\to1,\ s_i\to0$，$C$ 内 $s_i\le2\epsilon a$，$\sum_{i\in C}\pi_i R_i=0$。前两项距离估计由三角不等式及标准化至多再增加一倍距离给出。$B$ 内 $|r_j|\le h=(1+h_0)/2<1$ 最终成立。以下常数可依赖 $k,h,\mu$，与 $\epsilon$ 无关。

令
$$
 E=16\sum_{i\in C}\pi_i(|R_i|-a/2)_+,\qquad
 L_C=\sum_{i\in C}\pi_i s_i .
$$
正态一次尾矩给 $\mathbb E E\le C_1\exp(-c_1/\epsilon^2)L_C$。当成功集在 $A$ 中入选 $p\ge1/2$ 时，记 $m=1-p$。则
$$
   x+E\ge z-2am\ge z_Q+0.9\mu m,\qquad z\ge a+\mu m .               \tag{1}
$$
事实上，$z-z_Q\ge\alpha w m/g(0)\ge\mu m$ 最终成立。入选核心的组内权重至少 $1/4$。正向入选时 $z-x\le R_i$，反向入选时 $|R_i|\ge z$，$z-x-R_i\le4(|R_i|-a/2)_+$。未入选核心的 $-R_i\le a/2+(|R_i|-a/2)_+$。把这些式子对核心求和即得 (1)。

在 $F\setminus F_X$ 上若 $p\ge1/2$，则 $z_Q-E\le x<z_Q$。至多 $2^k$ 个端点是确定的，按 $x$ 对固定残差积分。若 $p<1/2$，则 $z-x\ge\mu/2$ 且 $x<c\le G^{-1}(\mu/2)$，故入选组员 $|R_i|\ge\kappa z$，$\kappa>0$ 固定。使用 1143 第 2 节，$D_i$ 取翻转前的残差，$b=\mu/2$。得到
$$
              \Pr(F\setminus F_X)\le C_2(\mathbb E E+aV).           \tag{2}
$$

## 2　在 $x=a+t$ 上寻找反方向的样本

固定 $d=\mu/100$。令 $\mathcal R$ 由下列条件给出，暂时不扣掉 $t<2E$。
* $0<t<d/4$，每个外部项满足 $a\le |Y_j|<d$。
* $A$ 中没有单独成功且门槛 $z\ge d$ 的子集，成功仍用原权重。
* 对所有 $0\le m\le2t/\mu$，
$$
              \sum_{i\in A}\pi_i\mathbf1_{\{|Z_i|<a+\mu m\}}>m .   \tag{3}
$$

于是
$$
                   \Pr(F_X\setminus F)\ge\Pr(\mathcal R)-2\mathbb E E .
                                                                        \tag{4}
$$
在该区域，代表和全部外部项一起成功。原检验若有成功集，必有 $z<d$，故 $1-p\le(z-a)/\mu<1/2$。由 (1)，若 $t\ge2E$ 就有 $m=1-p\le2t/\mu$，与 (3) 矛盾。扣除 $0<t<2E$ 用 $g\le1$ 和独立性。

以下两种积分都用同一个高门槛估计。沿一段参数，若 $Z_i=h_i+K_i$ 且始终 $|h_i|\le d/2$，$K$ 是固定分布的中心高斯向量，$\operatorname{sd}K_i\le s_i$，则可同时确保整段不出现第二条中的成功，所需排除的 $K$ 的概率为 $o(1)$。只要出现一次，就有
$$
      \alpha\sum_{i\in A}\pi_i
           \frac{\mathbf1_{\{|K_i|\ge d/2\}}}{G(2|K_i|)}\ge1 .
$$
因为入选项满足 $2|K_i|\ge z$ 且 $G(z)=\alpha w p$。左侧期望一致趋零，由 1143 式 (5) 的一维尾矩估计即得。函数 $h_i$ 不必随机独立，给定的上界即可。

## 3　第一类组员

对 $s_i>0$ 写 $\xi_i=R_i/s_i$，外部 $v_j=R_j/s_j$。固定 $\tau=1/4$ 及充分大的常数 $H\ge1$，后者只依赖 $k,h,\mu$，下一篇才定其大小。将满足以下任一条件的组员列入 $I$。
* $0<s_i\le Ha$。
* $s_i>Ha$ 且对所有 $j\in B$ 有 $|\operatorname{Corr}(\xi_i,v_j)|\le\tau$。

令 $b_i=\min(a,s_i)$。下面证明
$$
                    \Pr(\mathcal R)\ge c_2 \sum_{i\in I}\pi_i b_i .  \tag{5}
$$
取 $0<\lambda<d/100$ 固定。对于一行 $i\in I$，固定
$$
   Z_i=s\in[a-\lambda b_i,a-\lambda b_i/2],\qquad
          0\le t\le\delta s_i ,
$$
其中 $0<\delta<\lambda$ 稍后再缩小。对 $x=a+t$ 的这段积分，条件化在 $Z_i=s$，用同一向量 $K$ 实现条件路径
$$
 R_l(t)=l_l\,\xi_i(t)+K_l,\qquad
 \xi_i(t)=\frac{s-r_i(a+t)}{s_i},\qquad
 l_l=\operatorname{Cov}(R_l,\xi_i) .
$$
$K$ 是高斯正交残差，$\operatorname{sd}K_l\le s_l$，$|l_l|\le s_l$。这里 $a(1-r_i)=o(b_i)$ 一致成立，因为 $1-r_i\le s_i^2$。故 $|\xi_i(t)|\le3\lambda$，条件化所用密度 $\phi(\xi_i(t))/s_i\ge c/s_i$。当 $s_i\le Ha$ 时 $|\xi_i(0)|\ge\lambda/(4H)$。

有固定正概率使得整段满足 $\mathcal R$ 的前两条。先要求每个外部 $|K_j|<d/4$，联合概率至少为某个 $c_3>0$。把这些至多 $k$ 个线性函数写在 $k$ 维独立标准正态上，各系数向量长度至多为 1，取欧氏范数小于 $d/4$ 即可。外部 $Y_j(0)$ 的标准差或均值绝对值至少有一个有固定正下界。事实上，若 $s_i>Ha$，其标准差至少为 $\sqrt{1-h^2}\sqrt{1-\tau^2}$。若 $s_i\le Ha$ 且标准差小于 $\sqrt{1-h^2}/2$，则 $|l_j|\ge\sqrt{1-h^2}/2$，用 $\xi_i(0)$ 的下界以及 $|r_j|a\to0$ 即得。故对于充分小的固定 $\eta>0$，存在 $|Y_j(0)|\le2\eta$ 的概率至多为 $c_3/4$。这里用正态密度在零点附近有一致上界，若均值远离零，可直接对正标准差取密度上确界，退化常值也满足。取 $\delta<\eta/4$，整段各项移动不超过 $2\delta$，外部绝对值在 $[a,d)$ 内。又 $A$ 内 $|r_l(a+t)+l_l\xi_i(t)|\to0$ 一致成立。按第 2 节扣掉 $o(1)$ 概率即得所需结论。

## 4　按行分摊与首次失效

在 $x=a+t$ 写 $Q_0(t)=\sum_{l\in A}\pi_l\mathbf1_{\{|Z_l|<a\}}$。在 $\mathcal R$ 上，对各行给份额 $\pi_i\mathbf1_{\{|Z_i|<a\}}/Q_0(t)$，总和为 1。以 [1138 第 1 节](../1133-1142/1138-shared-weights.md) 的方法处理每一行。只用上节保留的路径，行 $i$ 全程满足 $|Z_i|<a$。

若 (3) 整段成立，则除去 $t=0$ 后对 $1/Q_0(t)$ 积分至少得 $\delta s_i$。否则令 $T$ 为首次失效时刻。失效集合是紧矩形中一个闭集的投影，因为严格小于的指示函数下半连续，参数上界闭合。存在 $m\le 2T/\mu$ 使 (3) 左端至多为 $m$，故 $m\ge\pi_i>0$。每个 $Z_l(t)$ 的斜率绝对值至多为 $2/s_i$，所以
$$
       T-\mu s_i m/4\le t<T
           \quad\Longrightarrow\quad Q_0(t)\le m .
$$
这段位于 $[0,T)$ 内，因为 $T\ge\mu m/2$。该段积分至少为 $\mu s_i/4$。这两种下界乘以 $g(a+t)$ 的固定正下界、$c/s_i$、保留路径的概率下界，再乘 $s$ 区间长度 $\lambda b_i/2$ 与行权重 $\pi_i$。按非负积分换序并求和即得 (5)。各行采用不同的条件路径，分摊规则始终是给定同一实际样本后的规则。

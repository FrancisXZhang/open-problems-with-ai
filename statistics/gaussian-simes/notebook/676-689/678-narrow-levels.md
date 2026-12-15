# 678　正态密度差除以双侧尾概率后的等高区间

2026-12-15。解析证明草稿待独立复核。固定 $0<\epsilon<1/4$ 和 $K>0$，令 $\tau\downarrow0$，$l=\log(1/\tau)$，$b>0$。记
$$
 D_b(q)=\phi((q-b)/\tau)-\phi((q+b)/\tau),\qquad
 h_b(t)=D_b(z_t)/t,\quad z_t=G^{-1}(t),\quad G=2\bar\Phi .
$$
设
$$
 \tau\le t\le1-\epsilon,\qquad |z_t-b|\le K\sqrt\tau .
$$
则对充分小的 $\tau$，集合
$$
 C_t=\{r\in[t,1):1/2\le h_b(r)/h_b(t)\le 2\}
$$
包含在 $[t,2t]$ 中，且
$$
 \boxed{\qquad |C_t|\le C\tau t\sqrt l .\qquad} \tag{1}
$$
这里 $|\cdot|$ 为 Lebesgue 测度。常数和小量起点可依赖 $\epsilon,K$，不依赖 $b,t$。

## 1　分位数坐标上的长度

对 $q>0$，
$$
 f(q)=\log\frac{D_b(q)}{G(q)}
    =-\tfrac12\log(2\pi)-\frac{(q-b)^2}{2\tau^2}
       +\log(1-e^{-2bq/\tau^2})-\log G(q).
$$
第三项凹。记 $a(q)=\phi(q)/\bar\Phi(q)$，有 $a'=a(a-q)\le1$，因为标准正态在大于 $q$ 条件下的均值是 $a$，二阶矩是 $1+qa$，方差非负。因此当 $\tau\le1/2$，
$$
 f''(q)\le-1/\tau^2+1\le-1/(2\tau^2).
$$
两端 $f$ 都趋于负无穷，右端可用 $a(q)\le a(0)+q$。在最大点两边分别单调。每一边上，若两个点距离为 $d$，则函数值之差的绝对值至少为 $d^2/(4\tau^2)$，从更靠近最大点的一端积分即可。故 $|f(q)-f(z_t)|\le\log 2$ 的集合至多有两个区间，总长度至多 $4\tau\sqrt{2\log 2}$。

## 2　排除时间超过两倍的另一段

由 $G(q)\le e^{-q^2/2}$，$z_t\le\sqrt{2l}$，同时 $z_t\ge z_{1-\epsilon}>0$。若 $r\ge 2t$，则
$$
 \log2\le \log(r/t)=\int_{z_r}^{z_t}a(q)\,dq
                \le C_1\sqrt l\,(z_t-z_r).
$$
于是 $b-z_r\ge c_1/\sqrt l$，因为 $\sqrt{\tau l}\to0$。故
$$
 D_b(z_r)\le C_2 e^{-c_2/(\tau^2 l)},\qquad
 D_b(z_t)\ge c_3 e^{-K^2/(2\tau)} .
$$
第二式使用 $b\ge z_{1-\epsilon}/2$ 及 $1-e^{-2bz_t/\tau^2}\ge1/2$。所以 $h_b(r)/h_b(t)<1/2$。在剩下的 $r\le2t$ 中，换元的导数满足 $|G'(z_r)|=r a(z_r)\le 2 C_1 t\sqrt l$，结合第 1 节即得 (1)。

## 3　跳过部分时间不增加等高集合的长度

若 $v\mapsto r(v)\in[t,1)$ 满足 $r(v_2)-r(v_1)\ge v_2-v_1$ 对一切 $v_2>v_1$ 成立，则 $r(v)\in C_t$ 的 $v$ 集合测度至多为 (1) 的右端。事实上单个区间的原像直径至多为原区间长度，再将至多两个区间的界相加即可。这里不假设 $r(v)$ 连续，特别允许 [667](../653-670/667-square-difference.md) 中的 $r(v)=t_{s+v}$。

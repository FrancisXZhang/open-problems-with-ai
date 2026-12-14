# 418　两个高斯坐标在末段的估计

2026-12-14。解析推导，待独立复核。记号见 [417](417-near-partners.md)。写 $G(x)=2\bar\Phi(x)$，$z(t)=G^{-1}(e^{-t})$，$\phi_s$ 为相关 $s$ 的二元标准正态密度，$\phi$ 为一元标准正态密度。对 $0\le s<1$ 令
$$
 k_s(x,y)=\phi_s(x,y)/(\phi(x)\phi(y)),\qquad
 k_s^*(x,y)=(k_s(x,y)+k_s(x,-y))/2 .
$$
双侧尾只依赖相关的绝对值。常数可依赖各处指定的固定区间。

## 1　尾概率

若 $X,Y$ 的绝对相关为 $r$，则
$$
 K_t(r)=e^{2t}\Pr(|X|,|Y|\ge z(t))
 \le C e^{t f(r)}
 \begin{cases}
 (1+t)^{-r/(1+r)},&0\le r\le1/2,\\
 (1+(1-r)t)^{-1/4},&1/2<r\le1 .
 \end{cases}\tag{1}
$$
对 $r<1$，左侧是 $k_r^*(z(t+U),z(t+U'))$ 的期望，$U,U'$ 独立单位指数。这来自两个独立标准正态分别取双侧尾后的分布。用
$$
 k_s(\pm x,\pm y)\le
 (1-s^2)^{-1/2}\exp\left(\frac{s(x^2+y^2)}{2(1+s)}\right),
 \qquad z(t)^2=2t-\log(1+t)+O(1).
$$
第一式用 $2xy\le x^2+y^2$，第二式由正态尾的 Mills 界得出。利用 $\mathbb E e^{(U+U')/2}=4$ 得到上界
$C(1-r)^{-1/2}e^{tf(r)}(1+t)^{-r/(1+r)}$。

若 $r>1/2$ 且 $v=(1-r)t\ge1$，多出的因子至多
$C v^{-1/2}t^{(1-r)/(2(1+r))}\le C'v^{-1/3}$，因为 $(1-r)\log(1/(1-r))$ 有界。若 $v<1$，用 $K_t\le e^t$ 和 $t(1-f(r))=v/(1+r)$。这也包括 $r=1$。对于 $r\le1/2$ 或 $v\ge1$，(1) 的上界仍适用于把一个或两个指数变量换为 0，或把两个参数 $t$ 分别换为较小的非负数，右侧仍用原来的 $t$。这由密度上界的单调性得到。

## 2　插值误差

以下 $T=\log m$，$\ell=100\log\log T$，$b^2=1-\ell/T$，只考虑充分大的 $T$。取 $x,y$ 在 $(0,\infty)$ 的固定紧区间，$z_x=z(T-\log x)$，$\lambda=T(1-r)$。对任意符号，
$$
 \int_{b^2 r}^{r}\phi_s(\pm z_x,\pm z_y)\,ds
 \le \frac{C}{m^2} e^{T f(r)}
 \begin{cases}
 \min(\ell r,(1+T)^{-r/(1+r)}),&r\le1/2,\\
 (1+\lambda)^{-1/4},&r>1/2 .
 \end{cases}\tag{2}
$$
用 $\phi(z_x)\phi(z_y)\le CT/m^2$ 和上一节密度界。若 $r\le1/2$，直接用长度得第一项。另用 $f'(s)\ge1/2$，把 $(1+T)^{-s/(1+s)}$ 换成右端点值损失至多 $e^{(r-s)\log(1+T)}$，因而积分给第二项。

若 $r>1/2$，令 $w=T(r-s)$，同样吸收上面的损失。去掉 $C e^{Tf(r)}/m^2$ 后至多余下
$$
 T^{(1-r)/(2(1+r))}
 \int_0^\infty e^{-w/4}(\lambda+w)^{-1/2}\,dw
 \le C(1+\lambda)^{-1/3}.
$$
当 $\lambda<1$ 时幂因子有界，积分在 0 可积。故允许 $r=1$。取 $\epsilon_T=(\log T)^{-1/2}$，在 $[0,\epsilon_T]$ 用 $\ell\epsilon_T$，在 $[\epsilon_T,1/2]$ 用 $e^{-c\sqrt{\log T}}$，可见第一行的上确界趋零。

## 3　弱相关时对齐不同门槛

令 $W=(\log T)^{1/10}$。对 $0\le r\le\epsilon_T$，$b^2 r\le s\le r$，$t_1,t_2\in[T-W,T+C_0]$，有
$$
 \left|\mathbb E k_s^*(z(t_1+U),z(t_2+U'))-k_r^*(z(T),z(T))\right|
 \le C e^{Tf(r)}r(W+\ell+1).\tag{3}
$$
也允许一个或两个指数变量恒为 0。确实 $(z^2)'\le2$，故两个平方及其几何平均数与 $z(T)^2$ 相差至多 $C(W+1+U+U')$。代入
$\log k_s=-\tfrac12\log(1-s^2)+(2sxy-s^2(x^2+y^2))/(2(1-s^2))$，再用 $r-s\le r\ell/T$，两个对数相差至多 $Cr(W+\ell+1+U+U')$。两密度比均由 $C e^{Tf(r)}e^{(U+U')/2}$ 控制。用 $|e^x-e^y|\le |x-y|\max(e^x,e^y)$ 并积分即得 (3)。

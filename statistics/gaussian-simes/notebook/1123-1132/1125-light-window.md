# 1125　两个门槛之间，保留权重平均的一阶项

2026-12-15。解析证明草稿，待独立复核。用 [1124](1124-light-reduction.md) 的全部设定。对于 $x=|X|$ 和 $u=a/\sigma,\ v_*=c/\sigma$，回忆
$$
 J=\{u\le x<v_*,\ \beta U(x)\le\beta L+C_0 T\},\qquad
 L=\sum_j\omega_j\mathbf1_{\{|Y_j|\ge a\}},\qquad
 U(x)=\frac{G(\sigma x)-t}{\beta}.
$$
整段宽度 $O(\beta)$。要估计 $\Pr(J)$，把所有 $Y_j$ 各自放宽 $O(\beta |r_j|)$ 会产生关于相关系数绝对值的一次误差，接近独立时难以使用。下面把一个共同的位移留在概率密度中。

## 1　结论

令
$$
    P_j(u)=\Pr(|N(r_j u,1-r_j^2)|\ge a),\qquad
    R_2=\sum_j\omega_j r_j^2 .
$$
则
$$
 \boxed{\quad
 \Pr(J)\le\beta\sum_j\omega_j P_j(u)
        +O(\beta D+\beta^2(W+R_2))+o(D) .
       \quad}                                                       \tag{1}
$$
此外
$$
     \sum_j\omega_j P_j(u)\le\min(1-\kappa,\ \alpha+C R_2)
                                                                    \tag{2}
$$
对某个 $\kappa>0$ 成立。因为 $a$ 有正下界，$u$ 有界，$|r_j|\le h<1$，中心区间有一致正概率。概率关于 $r_j$ 为偶函数且二阶导数一致有界，在零处为 $\alpha$。这就给出 (2)。

## 2　把代表的数值作为积分变量

按 $X$ 的符号同时翻转，使 $X=x$，$V$ 与残差仍是原来的联合分布。使用 $y=Y_l=r_l x+\tau V$ 作变量，则
$$
 Y_j=k_j y+\delta_j x+H_j,\qquad
 k_j=q_j/\tau,\quad \delta_j=r_j-k_j r_l,\qquad
 |k_j-1|+|\delta_j|\le C s_{jl}.
$$
最终所有 $k_j\ge1/2$。在过渡区 $|x-u|\le C\beta$，故
$$
      L\le L^+(y):=\sum_j\omega_j
       \mathbf1_{\{|k_j y+\delta_j u+H_j|\ge a-C\beta s_{jl}\}}.      \tag{3}
$$
$C$ 取充分大后固定。给定残差，$L^+$ 与 $U$ 无关。同时
$$
 T\le T^+(y)=\sum_i\pi_i b_i(y)\mathbf1_{\{b_i(y)\ge e\}},\qquad
 b_i(y)=C d_i(1+|y|)+|K_i| .
$$
这是因为 $V=(y-r_l x)/\tau$，$x$ 有界。对于任意固定 $k>0$，
$$
              \mathbb E\int_{\mathbb R} T^+(y)e^{-k y^2}\,dy=o(D).     \tag{4}
$$
确实，将 $e^{-k y^2}$ 归一化后是一个固定高斯密度，$b_i(y)$ 的四阶矩至多是 $C_k d_i^4$。用 $b_i\mathbf1_{\{b_i\ge e\}}\le b_i^4/e^3$ 以及 $\max_i d_i\to0$ 即可。

写 $f_x(y)=\phi((y-r_l x)/\tau)/\tau$，$U=U(x)$ 从 1 下降到 0。变元 $(U,y)$ 下密度为
$$
       \beta\frac{g(x)}{\sigma g(\sigma x)} f_x(y),\qquad
       \frac{g(x)}{\sigma g(\sigma x)}=1+O(D),\qquad
       f_x(y)\le C e^{-k y^2}
$$
其中可固定某个 $k>0$。把 $J$ 的要求放宽成 $U\le L^+(y)+C_0 T^+(y)/\beta$。固定 $y$ 和残差，去掉最后一项至多丢失 $C_0 T^+(y)/\beta$ 的 $U$ 长度。用 (4) 及密度上界积分，该项代价为 $o(D)$。于是
$$
 \Pr(J)\le \beta\,\mathbb E\int_{\mathbb R}\int_0^1
            \mathbf1_{\{U\le L^+(y)\}} f_{x(U)}(y)\,dU\,dy
                          +O(\beta D)+o(D).                          \tag{5}
$$

## 3　密度变化中的共同位移

若把 (5) 的密度换成 $f_u(y)$，双重积分中的 $U$ 长度恰是 $L^+(y)$。取残差期望后，由 (3) 和 $Y_j$ 给定 $X=u$ 的条件密度有一致上界，得到
$$
      \mathbb E\int L^+(y) f_u(y)\,dy
                   \le\sum_j\omega_j P_j(u)+C\beta W_l .             \tag{6}
$$

估计换密度的误差。先在被积函数的指示因子中减去并加回 $I(y)=\mathbf1_{\{|y|\ge a\}}$。对加回的部分，关于 $x$ 的导数满足
$$
       \left|\frac{d}{dx}\int I(y) f_x(y)\,dy\right|\le C r_l^2 ,
$$
因该尾概率关于均值为偶函数，二阶导数有界且均值为 $r_l x$。故这部分代价至多 $C\beta r_l^2$。

对差值部分，先用 $\sup_y|f_x(y)-f_u(y)|\le C\beta |r_l|$。再用
$$
 \begin{aligned}
 \mathbb E\int_{\mathbb R}\int_0^1
       |\mathbf1_{\{U\le L^+(y)\}}-I(y)|\,dU\,dy
     &=\mathbb E\int_{\mathbb R}|L^+(y)-I(y)|\,dy\\
     &\le C\sum_j\omega_j(s_{jl}+\mathbb E|H_j|)\le C W_l .
 \end{aligned}
$$
不等式来自两个区间的对称差长度。$I$ 的补集端点为 $\pm a$，(3) 各项的补集端点为
$(\pm(a-C\beta s_{jl})-\delta_j u-H_j)/k_j$，两端点各自改变量至多为 $C(s_{jl}+|H_j|)$。这一步允许所有 $H_j$ 相互依赖。最后
$r_l^2\le2R_2+2\sum_j\omega_j(r_l-r_j)^2\le2R_2+4W_l$。
将误差和 (6) 代入 (5)，由 $W_l\le W$ 即得 (1)。

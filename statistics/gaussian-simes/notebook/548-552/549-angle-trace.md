# 549　不等角时的质量二阶导数

2026-12-14。解析证明草稿，待独立复核。沿用 [548](548-three-sectors.md)。在 $t_1+t_2+t_3=\alpha$ 的开三角形内计算
$$
 \mathcal L=\partial^2_{e_1-e_2}+\partial^2_{e_2-e_3}+\partial^2_{e_3-e_1}.
$$
方向不归一化。下文的表给出 $\mathcal L F/2$，最后一类移动端点要在不同的最小投影之间相消。

## 1　一阶积分

固定 $a,\alpha$，对第 548 篇的 $I_i$ 暂把 $b=z_{\alpha-t_i},u=z_{t_j},v=z_{t_k}$ 看成三个独立质量的函数。关系 $u,v>b>a$ 在每个内部点的某邻域内保持。记
$$
 L_z=1/g(z),\quad \partial_i b=L_b,\quad\partial_j u=-L_u,\quad
 [x]_a=\max(-a,\min(x,a)).
$$
对右侧 $x\ge x_0$，$Q$ 段贡献给 $\partial_i I_i$ 的项和 $U$ 段贡献给 $\partial_j I_i$ 的项分别为
$$
 \begin{aligned}
 D_i &=-\Phi\left(\frac{[d]_a+c_Bb}{s_B}\right)
       +\Phi\left(\frac{[x_0]_a+c_Bb}{s_B}\right),\\
 D_j &=\Phi\left(\frac{\min(a,r_j)-c_Au}{s_A}\right)
       -\Phi\left(\frac{[d]_a-c_Au}{s_A}\right).
 \end{aligned} \tag{1}
$$
若 $d\ge a$ 则 $r_j\ge a$，第二行自动为零。左侧交换指标和角度，按第 548 篇第 3 节处理。$E$ 段没有质量导数。移动端点项因相邻值相同而抵消，包括 $x_0$ 处左右两侧的项。式 (1) 用到
$$
 \phi(x)g((z\pm c_D x)/s_D)/g(z)=\phi((x\pm c_D z)/s_D).
$$
一阶导数在切换处也成立。事实上固定质量时只有有限个 $x$ 处存在相邻分段相等，其他点可直接求导，局部差商一致有界。由 (1) 梯度局部 Lipschitz。以下称避开 $x_0=\pm a,\ d=\pm a,\ r_j=a$ 及所有换序版本的点为普通点。在质量平面这些例外集二维零测。第一类至多固定 $t_i$，第二类在固定 $t_i$ 时至多一个 $t_j$，第三类固定 $t_j$。

## 2　各端点对半个二阶导数和的贡献

在三变量延拓中，$\mathcal L/2=\sum_p\partial_{pp}-\sum_{p<q}\partial_{pq}$。右侧只有 $\partial_iD_i+\partial_jD_j-\partial_j D_i$。这是因为 $\partial_k D_i=\partial_k D_j=0$，左侧也没有 $j,k$ 之间的混合项。记
$$
 h=\tan(C/2),\quad B_0=\phi(hb),\quad
 f_B(x)=\phi((x+c_B b)/s_B),\quad f_A(x)=\phi((x-c_A u)/s_A).
$$
在每个普通点把下表所有适用行相加。若 $x_0>a$ 则该侧无贡献。

| 端点 | 条件 | 贡献 |
| --- | --- | --- |
| $Q$ 下端 | $-a<x_0<a$ | $h L_b B_0$ |
| $Q$ 下端 | $x_0<-a<d$ | $\cot B\,L_b f_B(-a)$ |
| $Q,U$ 相接 | $-a<d<a$ | $J_d$ |
| $Q$ 上端 | $x_0<a<d$ | $-\cot B\,L_b f_B(a)$ |
| $U$ 下端 | $d<-a$ | $-\cot A\,L_u f_A(-a)$ |
| $U$ 上端 | $d<a<r_j$ | $\cot A\,L_u f_A(a)$ |
| $U$ 上端 | $r_j<a$ | $\cot(A+B/2)L_u\phi(u\cot(A+B/2))$ |

其中
$$
 J_d=\frac{L_b}{s_C} f_B(d)
       \left[c_C(1+R^2)-R\right],\qquad
 R=L_u/L_b=\exp((u^2-b^2)/2). \tag{2}
$$
为核对符号，注意
$$
 \frac{x_0+c_B b}{s_B}=hb,\qquad
 \frac{d+c_B b}{s_B}=\frac{u-c_C b}{s_C},\qquad
 \frac{d-c_A u}{s_A}=\frac{c_C u-b}{s_C}.
$$
后两个自变量平方差为 $u^2-b^2$，故 $f_A(d)=R f_B(d)$。接点处三项分子依次为 $c_C L_b f_B(d),\ c_C L_u f_A(d),\ -L_u f_B(d)$。最后一行用 $(r_j-c_Au)/s_A=-u\cot(A+B/2)$。

## 3　删去最后一行的理由

将最小投影 $i$ 与第三项 $k$ 对换，仍让 $j$ 提供单项门槛 $u$。角度由 $(A,B,C)$ 变成 $(C,B,A)$，相应取朝向 $j$ 的一侧。由于 $C+B/2=\pi-(A+B/2)$，两次计算的 $r_j$ 相同。只要 $r_j<a$，两次都有 $d<r_j$，见第 548 篇。因此最后一行总成对出现，大小相等、符号相反。

令 $T_i^*$ 为对固定 $i$ 的两个方向把表中**前六行**相加。这里已允许去掉的端点跨不同 $i$ 配对，单独的 $T_i^*$ 一般不等于 $\mathcal L I_i/2$。对总概率有
$$
 \boxed{\quad\mathcal L F=2\sum_i T_i^* .\quad} \tag{3}
$$
[550](550-angle-sign.md) 将在 $a\ge0.065$ 给出 (3) 的统一正下界。

# 1011　强制质量和增量的变换

2026-12-15。解析证明草稿，待独立复核。沿用 [1010 式 (3)](1010-deletion-limit.md) 的 $i,j,\xi,\eta,c$。本篇将四重级数化为单积分。记 $\nu=\xi+\eta<1$，
$$
 H(y)=y-\xi(1-e^{-y})-\eta(1-e^{-y/2}),\quad
 c=1-\xi-\eta/2,\quad \psi=H^{-1}\quad(y\ge0).
$$
因 $H(0)=0,\ H'\ge c>0$，逆函数存在，$\psi'(0)=1/c$。

## 1　两个独立量

对 $j>0$，令 $V=j+l+q/2$。以下级数给出一个概率分布的 Laplace 变换，
$$
 \sum_{l,q\ge0}
     \frac{\xi^l\eta^q}{l!q!}\,j V^{l+q-1}\exp[-(\nu+x)V]
                                  = e^{-j\psi(x)}\quad(x\ge0). \tag{1}
$$
为验证等式，固定 $x$，设 $z=\nu+x$，令 $w=w(t)$ 满足
$$
       w=t f(w),\qquad f(w)=\xi e^{-z+w}+\eta e^{(-z+w)/2},\qquad w(0)=0.
$$
对 $h\ge1$，
$$
        [t^h]e^{jw(t)}=\frac jh [v^{h-1}]e^{jv}f(v)^h .
$$
这个系数公式可直接由 Cauchy 积分得到。先把 $h[t^h]$ 写成导数的 $[t^{h-1}]$，再在留数中换元 $v=w(t)$，有 $t=v/f(v)$，导数中的 $w'(t)\,dt=dv$。$\nu=0$ 时 (1) 直接成立。展开 $f(v)^h$，乘 $e^{-jz}$，即得到 (1) 左边 $l+q=h$ 的项，常数项对应 $h=0$。

代入 $t=1$ 也成立。从 0 迭代 $w\mapsto t f(w)$，形式级数各系数非负、逐次不减，且每个有限阶最终稳定。对 $t=1$，映射保持 $[0,\nu]$，导数至多为 $\xi+\eta/2<1$，故收敛到唯一不动点 $z-\psi(x)$。对迭代的指数级数使用单调收敛，就得到 (1)。取 $x=0$ 可知系数总概率为 1。

把 (1) 的 $j$ 换成 $i$，再对 $x$ 求导乘 $-c/i$，得到另一概率变量 $U=i+k+p/2$ 的变换
$$
 L_i(x):=\mathbb E e^{-xU}
       =\sum_{k,p\ge0}c\,\frac{\xi^k\eta^p}{k!p!}
                 U^{k+p}e^{-(\nu+x)U}
       =c\,\psi'(x)e^{-i\psi(x)}. \tag{2}
$$
在 0 处取右极限即可验证归一化。一切所需矩有限，亦由 1010 第 2 节的指数界得到。令 (1)、(2) 中的 $V,U$ 独立，联合概率恰为 1010 式 (3)。特别地
$$
        \mathbb E V=j/c,\qquad
        \mathbb E e^{-x(U+V)}=L_{i+j}(x).
$$

## 2　计算对数的期望

[1010](1010-deletion-limit.md) 的有向量为 $A_{ij}=i\mathbb E[(U+V)\log((U+V)/U)]$。用非负积分
$$
      \log\frac{U+V}{U}
          =\int_0^\infty \frac{e^{-xU}-e^{-x(U+V)}}x\,dx
$$
及独立性，记 $D(x)=L_i(x)-L_{i+j}(x)$，得到
$$
 \frac{A_{ij}}i=\int_0^\infty
             \frac{-D'(x)+(j/c)L_i(x)}x\,dx .
$$
在截断区间上分部积分，因 $D(x)/x\to j/c$ 当 $x\downarrow0$，且在无穷远趋零，得
$$
 \frac{A_{ij}}i=\frac jc+
       \int_0^\infty\left(\frac{j L_i(x)}{c x}-\frac{D(x)}{x^2}\right)dx .
$$
令 $y=\psi(x)$，由 (2) 的导数因子消去 Jacobian，
$$
 \boxed{\quad
  A_{ij}=i\left[\frac jc+
        \int_0^\infty e^{-iy}
             \left\{\frac j{H(y)}
                         -\frac{c(1-e^{-jy})}{H(y)^2}\right\}dy\right].
 \quad} \tag{3}
$$
这里 $i$ 始终是正实质量倍数。大括号中两项在零点须合并后再积分。事实上 $H(y)=cy+O(y^2)$，分子 $jH(y)-c(1-e^{-jy})=O(y^2)$。对参数的一阶导数也有相同抵消，在 $\nu\le b'<1$ 上一致，故零点附近及其参数导数均有界。无穷远的指数衰减保证可在 (3) 内求参数导数。

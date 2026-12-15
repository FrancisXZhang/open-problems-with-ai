# 683　零空余区间上带终点距离的切点矩

2026-12-15。解析证明草稿待独立复核。仍用 [681](681-interval-kernels.md) 的记号，$1/2<\beta\le1$，$W_\beta=\int_{(0,h]}p^{\beta-1}\,dR(p)<\infty$。假设 $P=P_0(0,h)<\infty$，这对几乎处处的 $h$ 成立。则
$$
 \boxed{\quad
 \frac1{\sqrt{2\pi}}\int_0^h t^\beta(h-t)P_0(0,t)P_0(t,h)\,dt
 \le C_\beta(h^{\beta+1/2}+h W_\beta)P .
 \quad} \tag{1}
$$
尤其右边只线性依赖带权高度 $W_\beta$。以下用 $\mathbb E_D[\cdot]=\mathbb E[\mathbf1_D\,\cdot]$，这是未归一化积分。所有常数只需依赖 $\beta$。

## 1　一个稍后用于比较的积分

将 $hP=\mathbb E_D[(y+V(h))y^{-3/2}]$ 中的 $V(h)$ 用 [653 式 (1)](../653-670/653-weighted-time.md) 展开。给定位置 $p$，写 $b=m(p)$。因
$$
 \int_0^b g(v)(y-v)^{-3/2}\,dv
   =\sqrt{2/\pi}\,\frac{\sqrt b}{y\sqrt{y-b}},
$$
得到
$$
 \int dR(p)\,\mathbb E_D\frac{\sqrt b}{y\sqrt{y-b}}
          \le \sqrt{\pi/2}\,hP . \tag{2}
$$
特别地，关于 $dR(p)$ 和通过路径的乘积测度，$b=y$ 只有零测度。后面使用含 $y-b$ 的分母都在此满测集上进行。

## 2　切点之后的余量部分

由 [681 式 (1)、(3)](681-interval-kernels.md)，(1) 左端是
$$
 \mathbb E_D\int_0^y\lambda(s)(y-s)^{-3/2}t_s^\beta
       \left((y-s)+\int_{\{m(p)>s\}}dV(p)\right)\,ds .
$$
先看括号内第一项，用 [681 式 (4)](681-interval-kernels.md) 放大 $t_s^\beta$。其中 $s^\beta$ 项的积分是 $C_\beta y^{\beta-1}$，期望至多 $C_\beta h^{\beta+1/2}P$。

其余部分对 $dV(q)$ 加入跳跃 $v$。置 $a=m(q)$，要计算
$$
 \int_0^a g(v)\int_{a-v}^{y-v}\lambda(s)(y-v-s)^{-1/2}\,ds\,dv
 \le 1/\sqrt y .
$$
若 $a=y$ 时为零。若 $a<y$，先对 $s$ 积分得
$\sqrt{2/\pi}\sqrt{y-a}/((y-v)\sqrt{a-v})$，再令 $v=a\sin^2\theta$ 得 $1/\sqrt y$。因此贡献至多 $W_\beta\mathbb E_D[y^{-1/2}]\le h W_\beta P$。

## 3　切点之后的累计时间部分

现在对括号里的 $dV(p)$ 加入跳跃 $v$。原 $b=m(p)$，在 $s<b-v$ 时 $t_s$ 不变。积分掉 $0<v<b-s$，由第 1 节的初等积分，待控制的量等于
$$
 C\int dR(p)\,\mathbb E_D
 \left[\frac1{\sqrt{y-b}}\int_0^b
       s^{-3/2} t_s^\beta\frac{\sqrt{b-s}}{y-s}\,ds\right] . \tag{3}
$$
仍用 [681 式 (4)](681-interval-kernels.md)。

先用 $s^\beta$。当 $b\le y/2$，方括号至多 $C_\beta y^{\beta-3/2}$，由 $R(h)h^\beta\le hW_\beta$ 得所需界。当 $b>y/2$，用 $\sqrt{b-s}/(y-s)\le(y-s)^{-1/2}$，内积分至多 $C_\beta y^{\beta-1}$。故方括号至多
$$
 C_\beta h^{\beta-1/2}\frac{\sqrt b}{y\sqrt{y-b}},
$$
此时使用 (2)。

## 4　切点前后各取一个跳跃

对 (3) 里剩下的 $q^{\beta-1}dV(q)$ 积分，原条件要求 $m(q)\le s<m(p)$，故只用 $q<p$。在 $q$ 处增加跳跃 $v$ 以前记 $a=m(q)\le b=m(p)$。加入后 $a,b,y$ 均减去 $v$，$y-b$ 不变。若 $a=b$，贡献为零。对 $a<b$，除常数和 $1/\sqrt{y-b}$ 外，内积分变为
$$
 \begin{aligned}
 &\int_0^a\frac{dv}{\sqrt v}\int_{a-v}^{b-v}
          s^{-3/2}\frac{\sqrt{b-v-s}}{y-v-s}\,ds\\
 &\quad=2\sqrt a\int_a^b
       \frac{\sqrt{b-l}}{l\sqrt{l-a}(y-l)}\,dl
 \le 2\pi\,\frac{\sqrt b}{y}.
 \end{aligned}
$$
等式用 $l=s+v$。上界用 $(b-l)/(y-l)\le b/y$ 和
$\int_a^b [l\sqrt{(l-a)(b-l)}]^{-1}dl=\pi/\sqrt{ab}$，后者令 $l=a+(b-a)\sin^2\theta$ 即得。再将对 $q$ 的积分放大到 $W_\beta$，对 $p$ 用 (2)，贡献至多 $C h W_\beta P$。

全部分拆都只对非负量使用 Tonelli 定理。第 4 节的两次选取不会重复用同一个位置，因为 $q<p$。合并即得 (1)。

# 902　在 5% 水平上直接核验条件份额反向

2026-12-15。解析证明草稿，附有限有理数核验，待独立复核。这是 [901 第 2 节](901-sharp-triples.md) 的具体例子。全体检验的无条件拒绝率仍严格小于 5%。

## 1　五个不同方向

令 $d=\alpha=1/20,\ v=7d/8,\ a=d/10^6$。三项两两相关为 $-1/2$，各有质量 $a$。它们可以用平面上三个互成 $120$ 度的单位向量对标准高斯向量取投影实现。再加入两个相互独立、也独立于该平面的标准正态，质量分别为 $v-2a$ 和 $d-v-a$。定义组外事件 $E$ 为这两项的 p 值依次落在
$$
                          (0,v-a),\qquad (d-a,d).
$$
其概率为 $(v-a)a>0$。也可将两项依次换成 $874998$ 和 $124999$ 个完全相同的副本，得到一百万项等权检验。若希望副本改成彼此独立的单项，要求同一批各项都落在指定区间，条件计算仍相同，事件概率会改变。

如 901 的构造，$Q(a)=v-a,\ Q(2a)=v,\ Q(3a)=d$。记 $G(x)=2\bar\Phi(x),\ g(x)=2\phi(x),\ \lambda=g/G$，令 $B,y,z$ 分别为这三个概率的 $G$ 反函数值。利用 [897 式 (3)](897-triple-ratio.md)，对每个组内 $i$，
$$
 1-\mathbb E[S_i\mid E]/a
   =\langle H\rangle_y-\langle H\rangle_z+
           \langle K_y\rangle_B-\langle K_y\rangle_y .
$$
$0\le K_y\le1$，且截断在 $y$ 的分布是截断在 $B$ 和限制在 $[y,B)$ 的混合，后一块占 $a/v$。所以最后两个平均之差至多是 $a/v$。

## 2　控制三项同时达标的部分

给定第一项取 $x$，另两项是 $(-x\pm\sqrt3\,N)/2$，$N$ 为一个标准正态。故对 $x\ge z$，
$$
 H(x)=G((x+2z)/\sqrt3)+
           1-G\left((x-2z)_+/\sqrt3\right).
$$
特别地 $H(z)=G(\sqrt3 z)$。令 $T(s)$ 为三项绝对值均至少为 $s$ 的概率。由移动边界公式 $-T'(s)=3g(s)G(\sqrt3 s)$。该公式在奇异端点仍成立，见 901 第 2 节。因此
$$
 \langle H\rangle_z=\frac3d\int_z^\infty g(s)G(\sqrt3 s)\,ds .
$$

本例有 $19/10<z<2$，$H(z)>1/2000$，下节给出界。由 $s<\lambda(s)<s+1/s$，对 $s\ge z$ 有
$$
 \frac{\sqrt3\,\lambda(\sqrt3 s)}{\lambda(s)}
  >\frac{3s^2}{s^2+1}>\frac73 .
$$
对数积分得 $G(\sqrt3 s)\le H(z)[G(s)/d]^{7/3}$，从而 $\langle H\rangle_z\le(9/10)H(z)$。另一方面，对 $x\ge z$，
$$
 \frac{\lambda((x+2z)/\sqrt3)}{\sqrt3\,\lambda(x)}
  <\frac{(x+2z)/3+1/(x+2z)}x
  \le 1+\frac1{3z^2}<\frac{10}{9}.
$$
于是 $H(x)\ge H(z)[G(x)/d]^{10/9}$。在 $[z,y]$ 积分，变量 $G(x)/d$ 在 $[7/8,1]$ 上取均匀平均。用 $u^{10/9}\ge1-(10/9)(1-u)$，得到
$$
 \frac1{d-v}\int_z^y g(x)H(x)\,dx
      \ge (1-10/144)H(z)>\frac{93}{100}H(z).
$$
故
$$
 \begin{aligned}
 \langle H\rangle_y-\langle H\rangle_z
   &<-\frac{d-v}{v}\frac3{100}H(z)<-\frac3{1400000},\\
 1-\mathbb E[S_i\mid E]/a
   &<-\frac3{1400000}+\frac8{7000000}=-10^{-6}.
 \end{aligned}
$$

## 3　有限常数

取 $79/100<g(0)<4/5$。Mills 比 $M(s)=G(s)/g(s)$ 在 $s>0$ 满足
$$
 \frac{s}{1+s^2}<M(s)<\frac{s^2+2}{s^3+3s}<\frac1s .
$$
前三项的比较可用 $M'=sM-1$。对两个有理式 $R$，$R'-sR+1$ 依次为 $2/(1+s^2)^2$ 与 $-6/(s^3+3s)^2$，把 $(R-M)e^{-s^2/2}$ 的导数积分到无穷即可。

令 $b=19/10$。利用 $e^{b^2/2}<31/5,\ e^2>36/5,\ e^6<410$，
$$
 G(b)>\frac{79}{100}\frac5{31}\frac{b}{1+b^2}>\frac1{20},
 \quad G(2)<\frac45\frac5{36}\frac37<\frac1{20},
$$
$$
 G(\sqrt3 z)>G(2\sqrt3)>
       \frac{79}{100}\frac1{410}\frac{53}{200}>\frac1{2000},
$$
其中 $2\sqrt3/13>53/200$。指数界及分数比较见[程序](../checks/audit_triple_ratio.py)和[记录](../results/triple-ratio-audit.txt)。

条件反向只说明任意固定组外数据的逐项证明在此失效。对未作条件化的五个方向，[545](../545-547/545-equiangular.md) 与 [39 式 (1)](../001-050/39-independent.md) 给出严格的 Simes 界。这里 $1-\alpha>0$，每次加入独立项都保留正系数的严格余量。

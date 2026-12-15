# 978　跨线事件和合并二元组的余量至少有一项足够大

2026-12-15。解析证明草稿，常数附[区间核验](../checks/check_near_copy.py)，待独立复核。沿用 [976](976-copy-comparison.md) 的记号，$L=\sigma z\le0.11$。令
$$
        r=|\operatorname{Corr}(X,Z)|\le h,\qquad
        \tau=\sqrt{1-r^2},\qquad W=\tau z\ge L .
$$
记 $D_X$ 为只使用 $(X,X,Z)$ 这三项、水平 $3t$ 时的 Simes 余量，即 $3t$ 减去拒绝概率。将证
$$
                       \boxed{\quad B_X+D_X\ge0.18\,t L .\quad} \tag{1}
$$
可能奇异的三元组只用到了两个非退化的二元边际。

## 1　复制组的余量公式

写 $C(u,v)=\Pr(p_X\le u,\ p_Z\le v)$，对 $x\ge0$ 定义
$$
 f(x)=\Pr(|Z|\ge z\mid X=x)
      =\bar\Phi((z-rx)/\tau)+\bar\Phi((z+rx)/\tau).
$$
$f$ 不减，因 $\phi((z-rx)/\tau)\ge\phi((z+rx)/\tau)$。复制后两个 $X$ 可以合并为质量 $2t$，$Z$ 的质量为 $t$。成功条件为 $p_X\le2t$，或 $p_Z\le t$，或两者均不超过 $3t$。故
$$
 \begin{aligned}
  D_X &= C(2t,3t)+C(3t,t)-C(3t,3t)\\
      &=\int_0^t [f(z_q)-f(z_{2t+q})]\,dq\\
      &\ge \int_z^y g(x)[f(b)-f(x)]\,dx \ge0 . \tag{2}
 \end{aligned}
$$
第二行使用二元标准高斯边际的交换对称性。第三行只把第一项用 $f(b)$ 下界，再对第二项换元。

记 $a=1.95$。由 [977 第 2 节](977-copy-cost.md) 表及 $\lambda\ge x$，
$$
 z(y-z)>0.30,\quad z(b-z)>0.732,\quad z(b-y)>0.46,
 \qquad y-z<0.2,\quad y/z<1.11 .
$$
前三个不等式分别由 $\log(3/2)/1.33,\ \log 3/1.5,\ \log2/1.5$ 给出下界。

## 2　第三项不太容易越过 $z$

先考虑 $r\le1/2$ 或 $W\ge1.1(1+r)$。取 $0\le q\le3/4,\ x=y+\sigma q$，则 $y\le x<b$，以及
$$
                       x-z\le0.275,\qquad z(x-z)<0.49 .
$$
第二式用 $z(y-z)\le\log(3/2)$ 和 $qL\le0.0825$。在此区间 $f(x)<0.21$，具体如下。

* $r\le1/2$ 时，$(z-rx)/\sqrt{1-r^2}$ 随 $r$ 递减，其导数的符号由 $rz-x<0$ 给出。因此 $f(x)\le\bar\Phi((a-0.275)/\sqrt3)+\bar\Phi(a)<0.21$。
* $r>1/2,\ W\ge1.1(1+r)$ 时，
$$
        (z-rx)/\tau=W/(1+r)-rz(x-z)/W
                                 \ge1.1-0.49/2.2 .
$$
另一端的标准化距离至少为 $a\sqrt3$，两尾概率之和也小于 $0.21$。

给定 $X=x$，有 $(y-hx)/\sigma\ge-q$ 且 $(y+hx)/\sigma>19$。所以
$$
 \Pr(|Y|<y,\ |Z|<z\mid X=x)\ge\bar\Phi(q)-0.210001>0 .
$$
这里只用并集界。由对称性和 $x<b$，积分给出
$$
 \begin{aligned}
 B_X&\ge\sigma g(y)\exp\left(-1.11L_0 q_0-\frac{(L_0 q_0)^2}{2a^2}\right)
                 \int_0^{q_0} [\bar\Phi(q)-0.210001]\,dq
           > 0.18\,tL ,
 \end{aligned}
$$
其中 $q_0=3/4,\ L_0=0.11$。最后用 $g(y)=2t\lambda(y)\ge2tz$，积分由 [977](977-copy-cost.md) 的 $M(0)-M(q_0)-0.210001 q_0$ 给出。

## 3　其余情形用二元组余量

此时 $r>1/2,\ W<1.1(1+r)$。写 $x=z+u/z$，
$$
           \mu(x)=(rx-z)/\tau=ru/W-W/(1+r).
$$
对 $x\ge z$，有 $\Phi(\mu(x))\le f(x)\le\Phi(\mu(x))+0.0004$，因为远侧尾至多为 $\bar\Phi(a\sqrt3)$。

若 $W\le0.4$，则 $r\ge\sqrt{1-(0.4/a)^2}>0.978$。取 $0\le u\le0.6W\le0.24$，有 $x\le y,\ \mu(x)\le0.6$，而
$$
                 \mu(b)\ge0.978\cdot0.732/0.4-0.4/1.978>1.58 .
$$
所以 $f(b)-f(x)>0.2$。这段的 $g$ 积分至少为 $3t(1-e^{-0.6W})\ge1.6Wt$，先用 $\lambda(s)\ge s$ 再用凹性及 $W=0.4$ 的端点。因此 (2) 大于 $0.32Wt\ge0.32Lt$。

若 $0.4<W<1.1(1+r)$，取 $0\le u\le0.3$，有 $x\le y,\ -1.1\le\mu(x)\le0.75$。并且
$$
        \mu(b)-\mu(x)\ge \frac{0.432r}{1.1(1+r)}>0.127 .
$$
从 $\mu(x)$ 向右取长 $0.127$ 的一段，完全位于 $[-1.1,1.1]$。于是 (2) 至少为
$$
        3t(1-e^{-0.3})[0.127\phi(1.1)-0.0004]
                    >0.18\cdot0.11t\ge0.18 L t .
$$
三种情形合并即得 (1)。[输出](../results/near-copy-checks.txt)列出核验通过的界。

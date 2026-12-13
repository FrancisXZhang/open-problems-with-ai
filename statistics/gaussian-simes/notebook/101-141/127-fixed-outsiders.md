# 127　保留少数外部取值后的接受投影

2026-12-13。证明草稿。设 $w=\alpha/(m\delta^2)\le1/64$，$\delta=1-\alpha,\ t=\alpha/m$，$m$ 充分大。将至多 $h\le m/4$ 个 p 值固定为任意数 $\boldsymbol p$。其余 $n=m-h$ 项独立均匀，仍按原 $m$ 项的全部门槛检查。记接受事件为 $A(\boldsymbol p)$，对剩余位置的标签交换不变。用 [126](126-exceptional-rows.md) 第 3 节的 $n$ 项归一化，写
$$
b_{\boldsymbol k}(\boldsymbol p)=E_I[\mathbf1_{A(\boldsymbol p)}P_{\boldsymbol k,n}(U)].
$$
这里 $P$ 在均匀坐标上用 $a_j(U_i)$，见 104。证明以下两个界。

## 1　任意次数的统一上界

$$
|b_{\boldsymbol k}(\boldsymbol p)|\le C(1+h)\delta\exp(Cd^{3/4}) .\tag{1}
$$
含 $k=0$ 常数项。当 $\alpha<1/2$，直接用二阶范数。若 $\alpha\ge1/2$，则接受时 $n$ 个独立点单独检验也全通过，所用水平为 $\alpha'=nt$，$\delta'=1-\alpha'=\delta+h t\le(1+h)\delta$，因为此时 $\delta\ge1/m$。当 $\alpha'<1/2$，右侧可直接放大常数，用 $|b|\le1$ 即可。否则用 [108 第 2 至 4 节](108-poisson-ballot.md)，对生成积分取绝对值后把事件扩大成独立点单独通过的事件，非负函数积分和 Cauchy 系数界仍成立，得到 (1)。

## 2　支撑很多时利用小门槛

给定固定整数 $J\ge0$ 以及 $0<s<1$。若 $h\le J,\ k\ge1$，我们还有
$$
|b_{\boldsymbol k}(\boldsymbol p)|
\le (C_{J,s} k)^{2k}\delta \,s^{-d}\, w^{k e(s)/2},
\qquad e(s)=(1-s)/(1+s).\tag{2}
$$
此界对 $\boldsymbol p$ 一致，包括并列及恰落在门槛上的情形，对所有固定 $J$ 在充分大的 $m$ 上成立。

若 $\alpha<1/2$，用拒绝事件的首次越线排名 $l$，类似 [115 第 3 节](115-local-projection.md)，剩余独立点中至少有 $l-h$ 个不超过 $v=lt$，因此指数放大界增加的因子至多 $2^J$。每个指定乘积上得至多
$$
(C_{J,s}k)^{2k}\delta\,t^{k/2}s^{-d} w^{k e(s)/2}.
$$
再乘 $\sqrt{N_{\boldsymbol k,n}}\le n^{k/2}$，得 (2)。这里使用了 $k\ge1$ 时乘积的平均为零。

若 $\alpha\ge1/2$，重做 115 第 4、5 节，取相同的 $K_0=\lceil\delta^{-2}\rceil$ 和从 $K_0$ 加倍的各排名 $K<m$。下面明确改变之处。先取任意指定的 $k$ 个普通位置的乘积。对其按 $v\ge K_0t$ 进行条件平均，用 $n$ 个点的复乘积生成式
$$
F=1+n^{-1/2}g,\qquad
g=\sum_{i=1}^k z_i a_{j_i,v}.
$$
各 $|z_i|=\gamma_s s^{j_i}v^{-e(s)/2}/k$，使 $\|g\|_2+\int_0^1 |g(p)|p^{-1/2}dp\le1/16$。仍取 $f=|F|,\ H(x)=\int_0^x f/\int_0^1 f$。用 $nf$ 泊松化，左端只要求普通点通过前 $K_0$ 个排名，原事件包含在此放松事件内。平均每段在未扰动时为 $nt=\alpha'$，因 $\delta'\le(1+J)\delta$，漂移之和至多 $2\delta'\sqrt{K_0}+C\le C_J$。$K_0\le n/8$，末段仍有至少 $n/2$ 的均值，得到通过概率至多 $C_J\delta$。

对后续排名越线，若 $K\delta^2<16(J+1)$，直接用 $1\le C_J e^{-c K\delta^2}$。其余情形在 $l>K$ 越线时，普通点至少有 $l-h\ge (1-\delta/8)l$ 个落在 $[0,lt]$，因为 $J/K\le\delta^2/16\le\delta/8$。而 $nH(lt)\le(1-\delta/2)l$，$nH(Kt)\ge c K$，由 $nt\in[3/8,\alpha]$ 及 115 第 4 节同样的 Cauchy 界。于是普通点计数 $N(lt)$ 对应的反向鞅 $H(Kt)N(lt)/H(lt)$ 的最大值至少 $nH(Kt)(1+\delta/4)$。用 $\theta=\delta/8$ 的指数次鞅，得越线概率至多 $C_J e^{-cK\delta^2}$。与前段通过事件方向相反，独立点的单调事件比较仍给出两概率乘积上界。

最后，固定点对各门槛的贡献是确定的，故条件期望塔式分解和 115 一样。对普通点提取各 $z_i$ 的一次系数时得到的因子为 $(n)_k n^{-k/2}$。投影有 $\sqrt{N_{\boldsymbol k,n}}\le n^{k/2}$ 个归一化倍数，按层求和后得 (2)。当某个排名超过 $n$ 时，反向鞅仍以 $lt\le\alpha$ 的整段质量定义，不要求门槛的编号小于普通点数。

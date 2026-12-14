# 655　任意高斯方向的二阶边界极限

2026-12-14。解析证明草稿，待独立复核。固定 $A,c>0$ 和任意 [621](../615-629/621-bridge-compactness.md) 的方向测度 $\mu$，$\nu=\nu_\mu$，$P=P_x$，$\|x\|\le1$。记
$$
 e_\mu(x)=\int\langle x,y\rangle^2\,d\mu(y),\qquad
 Q(c)=\Psi(A,c;\nu),\qquad \Lambda_\nu=\Lambda_{\nu,k_c},
$$
其中 $k_c$ 见 [650](../650-652/650-one-point-increment.md)，$\Lambda$ 见 [654 式 (3)](654-conditional-boundary.md)。$\Lambda_\nu$ 在给定 $\nu$ 后已经对辅助运动取期望。

**结论。** [651 第 4 节](../650-652/651-mass-boundary.md) 的有限极限对上述全部模型成立。精确地，
$$
 \boxed{\quad
 \ell_x=\lim_{s\downarrow0}\frac1s
   \mathbb E[\mathbf1_D\mathbf1_{\{m(P)\le s\}} k_c(y-s)]
 =\mathbb E\Lambda_\nu([P,1])+
      \mathbf1_{\{e_\mu(x)=0\}} Q(c)<\infty .
 \quad} \tag{1}
$$
这里 $y=1-V(1)$。不要求非奇异、有限秩、有限个方向或相关系数上界。由 [651](../650-652/651-mass-boundary.md)，$\ell_x$ 还有一个只依赖 $A,c$ 的严格正下界。右侧额外的一项来自随机 $P$ 逼近零，单独使用给定 $P$ 后的逐点极限会漏掉它。

## 1　有非零相关时，原表很早就有一批小 p 值

若 $e_\mu(x)>0$，则存在 $0<\theta\le1$ 和 $\gamma>0$，使
$$
 S=\{w:|\langle x,w\rangle|\ge\theta\},\qquad \mu(S)=\gamma .
$$
取 $Z_x=\langle x,Y\rangle+\sqrt{1-\|x\|^2}\,N$，$P=G(|Z_x|)$，$G=2\bar\Phi$。用同一公共序列和新的独立噪声生成任意 $w$ 处的 $Z_w$。它与 $Z_x$ 的相关为 $\rho=\langle x,w\rangle$。对 $0<u<1$ 记
$$
 z_u=G^{-1}(u),\quad v=G(\theta z_u/2),\quad
 \delta=\exp(-\theta^2 z_u^2/8).
$$
在 $|Z_x|\ge z_u$ 时，对 $w\in S$ 有
$$
 \Pr\{G(|Z_w|)>v\mid Z_x\}\le\delta .
$$
因为条件均值绝对值至少为 $\theta z_u$，标准差至多为 1，落在 $(-\theta z_u/2,\theta z_u/2)$ 要向均值相反的方向偏离至少 $\theta z_u/2$。条件方差为零也成立。

将此估计对 $S$ 积分。$R(v)=A\nu([0,v])$，给定全部公共变量和 $Z_x$ 后，生成 $Z_w$ 的私有噪声仍独立。因此
$$
 \Pr\{P\le u,\ R(v)<A\gamma/2\}\le 2u\delta .
$$
确实事件要求 $S$ 中给出大于 $v$ 的 p 值的条件概率积分超过 $\gamma/2$，而在 $P\le u$ 上该积分的无条件贡献至多为 $u\gamma\delta$。

用 [654](654-conditional-boundary.md) 的 $B=\sup_t R(t)/\sqrt t$。在另一部分，$B^2\ge (A\gamma)^2/(4v)$。由 $v\le\delta$ 和 $e^{-b/v}\le v/b$ 对 $b>0$ 成立，
$$
 \mathbb E[\mathbf1_{\{P\le u\}}e^{-B^2/4}]
 \le (2+16/(A\gamma)^2)u\delta
 \le C_{A,\gamma}\,u^{1+\theta^2/8}. \tag{2}
$$
最后一步由 $u\ge 2\phi(z_u+1)\ge C e^{-z_u^2}$。在 $2^{-j-1}<P\le2^{-j}$ 上用 (2) 求和即得
$$
 \mathbb E[e^{-B^2/4}/P]<\infty .
$$
这正好支配 [654 式 (1)](654-conditional-boundary.md) 的第一界，乘 $\|k_c\|_\infty$ 后对 (3) 使用支配收敛即可得 (1) 的非零相关分支。所得上界对给定共同 $\theta,\gamma$ 的全部方向一致。

## 2　完全独立时的起点项

若 $e_\mu(x)=0$，则 $P$ 独立于 $\nu$。例如对任意有限个独立抽取的原方向，给定这些方向后，$Z_x$ 与原正态向量的全部协方差几乎必然为零，所以独立。让经验测度按给定公共变量的条件大数定律趋于 $\nu$，即得断言。故只需按均匀的 $p$ 做普通积分。

在 $p>2s$ 时，用 [654 式 (1)](654-conditional-boundary.md) 的第二界支配除以 $s$ 的被积函数。确实
$$
 \mathbb E\int_0^1\frac{I_p}{\sqrt p}\,dp
 =A\int_0^1\int_0^1\frac{dp\,dr}{(p\vee r)\sqrt p}
 \le4A\int_0^1\frac{dr}{\sqrt r}=8A .
$$
因此该段极限是 $\mathbb E\int_0^1\Lambda_\nu([p,1])\,dp$。

在 $0<p\le s$ 时 $m(p)\le p\le s$，除以 $s$ 后贡献恰为
$\mathbb E[\mathbf1_D k_c(y-s)]\to Q(c)$。在 $s<p\le2s$ 上令 $p=su$，$1<u\le2$。几乎必然，在 $D$ 上
$$
 m(t)/t\to1\qquad(t\downarrow0).
$$
事实上由 [647](../636-649/647-density-positive.md)，$\int r^{-1/2}d\nu(r)<\infty$ 几乎必然。由 [648 第 2 节](../636-649/648-atom-coefficient.md) 的二进段反射估计，将分段起点取 0，得 $V(t)=o(t)$。所以对于每个 $\epsilon>0$，充分小的 $r$ 都有 $r-V(r)\ge(1-\epsilon)r$。在其余紧尾段内 $D$ 给出严格正的最小余量，故对小 $t$ 有 $m(t)\ge(1-\epsilon)t$。因此 $m(su)>s$ 最终成立，此段用有界收敛得到零。合并三段得 (1)。

## 3　对正向增量的推论

由 [651 第 4 节](../650-652/651-mass-boundary.md) 和 [650 式 (3)](../650-652/650-one-point-increment.md)，
$$
 Q_{P_x}^+(h,c)
 =Q(c)-hJ(x)+h^2
   \left(\tfrac12 Q''(c)+Q'(c)/c-H N_{P_x}+\ell_x\right)+o(h^2)
 \quad(h\downarrow0).
$$
这是增加一个实际 p 值的单侧二阶展开。对于内部向量 $x$，反复独立抽取私有噪声是另一种扰动。尚不能由本式单独断言原测度沿任意有符号方向存在二阶导数。

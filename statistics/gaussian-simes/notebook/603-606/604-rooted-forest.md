# 604　无环条件下的精确表示与协方差

2026-12-14。解析证明草稿，待独立复核。沿用 [603](603-random-mapping.md) 的随机映射及符号。以下只对辅助随机映射作条件化，原表中的 p 值仍可任意相关。

## 1　无环的概率

记 $\mathcal F$ 为整个映射没有有向环，包括自环。此时每个新增项的路径都终止于某个原项或标号 0，形成一片有根森林。则
$$
 \Pr(\mathcal F)=D=1-\sum_a s_a .
$$
证明。对所有可能的有向环作容斥。两个不同且有共同顶点的环不能同时出现。固定非空的顶点集 $I$，覆盖 $I$ 的若干个不交环与 $I$ 上的置换一一对应，每个置换指定的边同时出现的概率都是 $\prod_{a\in I}s_a$。容斥中的符号为 $(-1)^{\#\mathrm{环}}=(-1)^{|I|}\operatorname{sgn}(\pi)$。若 $|I|\ge2$，与固定对换复合后符号抵消。只剩空集与单点。

记 $T$ 为全部随机映射下原项最终得到的质量向量，环及其流入项都归入标号 0。则
$$
 \Pr(\mathcal F\mid T)=\frac{\delta}{1-|T|}. \tag{1}
$$
事实上，先指定各个原项最终收下哪些新增顶点。对剩余新增顶点集 $K$ 的约束只是它们都指向 $K$ 或 0。因为已指定的顶点须在各自集合内部走到对应原项，这些条件与 $K$ 的出边独立。故在 $K$ 中，指向概率按总质量 $\delta+\sum_{a\in K}s_a=1-|T|$ 归一化。对这张小图用刚才的无环概率，得到 (1)，再只条件于 $T$ 即可。

## 2　接受概率

由 [603 式 (2)](603-random-mapping.md) 和 (1)，
$$
 \boxed{\quad 1-F_\perp(t;s)=D\,\mathbb E[1-F(T)\mid\mathcal F].\quad} \tag{2}
$$
两边都等于 $\delta\,\mathbb E B(T)$。特别地，这个公式对固定原 p 值、只随机抽取新增独立均匀项时也成立，此时右方的 $1-F(T)$ 换成给定原 p 值的接受指示量。

## 3　无环条件下随机质量的矩

令 $x=t/D$，$\beta=|x|$，$L$ 为 [603 第 3 节](603-random-mapping.md) 的环及所有流入环的新增质量。下文 $\ell=\mathbb E L$ 是**没有条件化**的期望。则
$$
 \boxed{\quad \mathbb E[T\mid\mathcal F]=x,\qquad
 \operatorname{Cov}(T\mid\mathcal F)=\ell(\operatorname{diag}x-xx^\top).\quad} \tag{3}
$$
如前把原项与 0 合为一个终点。即使给定无环，各出口再选去向仍独立，因为无环只依赖合并后的图。于是
$$
 T=Dx+\sum_h C_h Z_h,\qquad \sum_h C_h=1-D .
$$
出口变量的均值为 $x$，协方差为 $\operatorname{diag}x-xx^\top$。这证明第一式，第二式只差系数 $K=\mathbb E[\sum_h C_h^2\mid\mathcal F]$。

在未条件化的图中，$\mathbb E|T|=(1-\ell)\beta$。由 (1)，
$$
 \mathbb E[(1-|T|)|T|\mid\mathcal F]
 =(1-\beta)\mathbb E|T|=(1-\beta)(1-\ell)\beta .
$$
左侧又是 $\beta(1-\beta)-K\beta(1-\beta)$，故 $K=\ell$，因为 $0<\beta<1$。由 [603 式 (3) 的证明](603-random-mapping.md)，$\ell\le\sum_a s_a^2/D^2$。

## 4　误差与有限核对

原 p 值边际均匀时，由 (2)、(3) 和 [603 第 4 节](603-random-mapping.md) 的并集界，
$$
 \left|\frac{1-F_\perp(t;s)}{\delta}-B(x)\right|
 \le\frac{k2^{k-1}}{1-\beta}
       \sqrt{k(\beta-\|x\|_2^2)\ell}. \tag{4}
$$
这里 $k$ 是原表大小，不计新增项。该式也给出 [603 式 (5)](603-random-mapping.md) 的另一条证明。

[精确核对程序](../checks/audit_random_forest.py)以整数和有理数分别枚举随机映射与独立均匀变量所在的网格单元。对分母为 $M$ 的质量，所有门槛都是 $1/M$ 的整数倍。每个新增均匀 p 值落在 $((l-1)/M,l/M]$ 的全部取值可以精确地用右端点代替。原始判定按排序前缀，删去独立项后按所有非空子集。核对包含自环、较长的环、并列 p 值和不同质量。程序还核对条件均值、协方差、无条件均方界和 (1)。

[运行记录](../results/random-forest-audit.txt)中有 181 张质量表、13,681 张随机映射、13,498 组固定原始输入和 4,049,676 个完整网格单元。这些是有限情形的精确核对，通式仍由上述证明给出。

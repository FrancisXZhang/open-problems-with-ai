# 1004　保持总水平的平均删项比较，十六项就会失效

2026-12-15。解析证明草稿，待独立复核。以下否定一个比双侧高斯 Simes 不等式强的归纳命题。例子本身满足 Simes 不等式。

[第 11 篇第 2 节](../001-050/11-dimension.md)已在较高水平以八项否定了每次都能找到有利删项的命题。这里检验该障碍是否延续到趋零水平，另在第 1005 篇给出 5% 的正定全正相关例子。

## 1　尝试的归纳式

设 $F_m(\alpha)$ 是等权双侧高斯 Simes 拒绝概率。去掉第 $i$ 项，其余项重新等权，门槛从 $k\alpha/m$ 改为 $k\alpha/(m-1)$，记拒绝概率为 $F_{-i}(\alpha)$。考虑
$$
                 F_m(\alpha)\ \stackrel{?}{\le}\
                         \frac1m\sum_i F_{-i}(\alpha). \tag{1}
$$
如果 (1) 普遍成立，就能从 $F_1(\alpha)=\alpha$ 开始直接归纳。下面证明对每个固定整数 $m\ge16$，水平充分小时，存在高斯相关矩阵使 (1) 严格反向。

取标准正态 $X,Y$ 的相关为 $r\in(0,1)$，$Z$ 为独立标准正态。使用 $X$ 的两个副本，$Y$ 的两个副本，$Z$ 的 $m-4$ 个副本。先合并相同 p 值并相加质量。删去一项后，合并的三个质量仍都为正。

## 2　一个独立变量与一对相关变量

记 $p_X=2\Phi(-|X|)$ 等，$J(x,y)=\Pr(p_X\le x,p_Y\le y)$，
$$
        D(x,y)=J(x,x+y)+J(y,x+y)-J(x+y,x+y).
$$
$D(x,y)$ 是只保留这一对、质量为 $x,y$ 时的总质量减拒绝概率，下称余量。若三项质量为 $u,v,w$，$\alpha=u+v+w$，则三项余量为
$$
 \boxed{\quad D_3(u,v,w)=(1-\alpha)D(u,v)
                         +uD(v,\alpha-v)+vD(u,\alpha-u).\quad} \tag{2}
$$
当 $p_Z\le w$ 时必拒绝，$p_Z>\alpha$ 时只看 $X,Y$。中间区间上，令
$$
   U=u+w\mathbf1_{\{p_Z\le w+u\}},\qquad
   V=v+w\mathbf1_{\{p_Z\le w+v\}} .
$$
拒绝当且仅当 $p_X\le U$、$p_Y\le V$ 或二者均不超过 $\alpha$。条件概率为
$$
              U+V-J(U,\alpha)-J(V,\alpha)+J(\alpha,\alpha).
$$
在 $(w,\alpha]$ 积分，$U=\alpha-v$ 的区间长度为 $u$，$U=u$ 的区间长度为 $v$，$V$ 同理。加上另外两个区间，整理即得 (2)。只要 $0<r<1$，由 [984 式 (1)](../983-990/984-pair-constant.md) 的严格递增性，每个正质量的二项余量都严格为正。因此本组例子的所有拒绝概率都严格小于各自的总水平。

## 3　不依赖数值积分的反向比较

固定 $m$，令 $r=\alpha\downarrow0$。对固定的正整数 $i,j,N$，$i+j<N$，记
$$
    D_{i,j;N}=D_3(i\alpha/N,j\alpha/N,(N-i-j)\alpha/N),\qquad
    f(i,j)=(i+j)\left(i\log\frac{i+j}{i}+j\log\frac{i+j}{j}\right).
$$
写 $a=z_\alpha=\Phi^{-1}(1-\alpha/2)$。有
$$
              D_{i,j;N}=(1+o(1))\,r^2\alpha^2 a^2\,\frac{f(i,j)}{N^2}. \tag{3}
$$
证明。对 $K(x)=2z_x\phi(z_x)$，由 [984 第 4 节](../983-990/984-pair-constant.md) 的二元密度展开，
$$
       D(u,v)=\frac{r^2}{2}K(u+v)
                     [K(u)+K(v)-K(u+v)]+O(r^4).
$$
分部积分两次得 $K(x)=x(z_x^2+1+O(z_x^{-2}))$，且任意固定 $c>0$ 有 $z_{c\alpha}^2=a^2-2\log c+o(1)$。取 $u=i\alpha/N,\ v=j\alpha/N$，则
$$
 \begin{aligned}
 K(u+v)&\sim \alpha(i+j)a^2/N,\\
 K(u)+K(v)-K(u+v)&=(2\alpha/N)\left(i\log\frac{i+j}{i}+j\log\frac{i+j}{j}\right)+o(\alpha).
 \end{aligned}
$$
因 $r=\alpha$，$r^4=o(r^2\alpha^2a^2)$。在 (2) 的后两项同样取固定比例，各另有一个 $O(\alpha)$ 因子。故得 (3)。

现在 $F_m=\alpha-D_{2,2;m}$，而删项平均余量为
$$
            \frac{m-4}{m}D_{2,2;m-1}+\frac4m D_{1,2;m-1}.
$$
因此
$$
 \lim_{\alpha\downarrow0}
 \frac{F_m-m^{-1}\sum_i F_{-i}}{\alpha^4 a^2}
   =\frac{m[4f(1,2)-2f(2,2)]-f(2,2)}{m^2(m-1)^2}. \tag{4}
$$
其中 $f(1,2)=9\log3-6\log2,\ f(2,2)=16\log2$。在 $m=16$ 时分子为
$$
                 48\log(3^{12}/2^{19})>0,
                 \qquad 531441>524288 .
$$
分子随 $m$ 递增，所以对每个固定 $m\ge16$，充分小水平下 (1) 严格反向。这里只构造了一族例子，不判定反向比较所需的最小维数。

## 4　推论

任何预先固定、与相关矩阵无关的删项概率向量也不能普遍替代 (1) 的均匀平均。若某个这样的概率向量对所有相关阵都有效，将相关阵同时置换行列后对全体置换取平均，就得到 (1)。[1007](../1007-1009/1007-symmetric-deletion.md) 进一步否定按矩阵挑出单项的上界。带补偿项的递推仍可研究。

[下一篇](1005-deletion-certificate.md)给出 5% 的具体区间证书，并显式消除完全复制带来的奇异性。

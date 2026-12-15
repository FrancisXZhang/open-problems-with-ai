# 1101　多组同时偏大时，比较代表成功而组内失效的部分

2026-12-15。解析证明草稿，待独立复核。沿用 [1098](1098-group-radius.md)、[1099](1099-isolated-crossings.md)、[1100](1100-joint-crossings.md) 的所有设定。下文证明，当代表之间相关绝对值至多为固定 $h<1$，且组内 $s_{ij}\le\sigma\le (1-h)^2/10^5$ 时，对充分大的 $a$ 有
$$
          \boxed{\qquad
       \Pr(F)\le\Pr(F^*)-\tfrac12\sum_D S_D .
                 \qquad}                                            \tag{1}
$$
特别地，如果某组内的 p 值没有完全重合，则原拒绝概率严格小于代表拒绝概率。各组可以有不同的总权重，只需均至少为固定的 $m_0>0$。

## 1　为什么还要处理一次损失

取 $N\ge2$。直接由 1099 的 $\Omega$ 定义，
$$
  \Omega\le\mathbf1_{F\setminus F^*}
                  +\sum_D\mathbf1_{A_D^*\setminus A_D}.
$$
第一项由 1100 式 (1) 控制。若第 $D$ 个差集发生，则 $|X_D|\ge b_D$，另有一个 $E\ne D$ 满足 $|X_E|\ge\tau a$。以下对每个有序组对证明
$$
   \Pr(A_D^*\setminus A_D,\ |X_E|\ge\tau a)
       \le C e^{-90\eta a^2}(S_D+\alpha u_D).                      \tag{2}
$$
单用另一个代表的尾概率没有 $u_D$ 因子，不能满足 (1) 在接近等号时的要求。

## 2　保持代表值，改变一个正交坐标

写 $X=X_D$，$X_E=rX+\sqrt{1-r^2}\,Y$，其中 $|r|\le h$，$X,Y$ 独立标准正态。按 1099 式 (5)，可先去掉 $|X|>B$，代价至多为 $C\alpha u_D e^{-10a^2}$。当 $|X|\le B$，$|X_E|\ge\tau a$ 要求
$$
       |Y|\ge (\tau-h(1+\eta))a\ge\delta a/2=:p .
$$
因而
$$
       \Pr(|Y|\ge p)+\mathbb E[|Y|\mathbf1_{\{|Y|\ge p\}}]
             \le C\exp(-125\eta a^2).                              \tag{3}
$$
这里 $\delta=1-h,\ \eta=\delta^2/1000$。

将组内成员表示为
$$
       Z_j=\rho_{i_Dj}X+f_jY+R_j,\qquad |f_j|\le s_{i_Dj}.
$$
残差向量 $R$ 与 $(X,Y)$ 独立。记 $u=u_D$。把 $s_{i_Dj}>u$ 的组内成员称为例外成员，依 1098 式 (1) 其组内权重至多为 $u$。若 $u\ge q_0/2$，则用 $|X|\ge b_D$ 与 (3) 独立相乘，加上前一段去掉的事件，得
$$
       C\alpha g_D e^{-125\eta a^2}
       + C\alpha u e^{-10a^2}
            \le C\alpha u e^{-90\eta a^2},
$$
因为 $q_0^{-1}\le C e^{3\eta a^2}$。下设 $u<q_0/2$。

记 $A'_D$ 为 $A_D$ 中要求存在权重至少 $q_0$ 的同向成功集的事件。在 $|X|\le B$ 上，若 $A_D$ 成立而 $A'_D$ 不成立，必有一个成功集，其门槛 $z>T$，各成员都满足
$$
        |Z_j-X|\ge z-B\ge\eta z/4 .
$$
由 1099 式 (4) 可得
$$
       \Pr(A_D\setminus A'_D,\ |X|\le B)\le C\alpha u e^{-10a^2}.   \tag{4}
$$

固定 $X$ 的符号以及 $R$，记 $x=|X|$。将 $Y$ 从 $y'$ 改至 $y$，有如下确定的蕴含关系，
$$
       A'_D(x,y')\quad\Longrightarrow\quad A_D(x+t,y),
       \qquad t=\frac{u}{c}
                   \left(|y-y'|+\frac{2}{a q_0}\right).
                                                                    \tag{5}
$$
事实上，删掉成功集中的例外成员，损失的权重至多为 $g_D u\le u$，占比至多为 $u/q_0<1/2$。门槛提高至多 $2u/(a q_0)$。其余每项同方向的投影改变至少为 $ct-u|y-y'|$，故仍然成功。

## 3　用积分控制未成功的条带

固定符号与残差，记
$$
   L(y)=\int_{b_D}^B\mathbf1_{\{A_D(x,y)\ {\rm fails}\}}g(x)\,dx
$$
并以 $A'_D$ 代替 $A_D$ 定义 $L'(y)$。由 (5) 和密度 $g$ 在正半轴不增，
$$
               L(y)\le L'(y')+g(b_D)t .                            \tag{6}
$$
确实，靠近下端长度至多 $t$ 的部分直接估计，其余若在 $x$ 未成功，在 $(x-t,y')$ 也必未满足 $A'_D$，此时 $g(x)\le g(x-t)$。当 $t>B-b_D$ 时同一上界仍成立。

取独立的标准正态 $Y'$，对符号、残差、$Y'$ 平均。注意
$$
 \begin{aligned}
     \mathbb E L'(Y')
       &\le \Pr(A_D^*\setminus A_D)+C\alpha u e^{-10a^2}\\
       &= S_D+\Pr(A_D\setminus A_D^*)+C\alpha u e^{-10a^2}\\
       &\le S_D+C\alpha u e^{6\eta a^2},
 \end{aligned}
$$
分别由 (4)、概率差恒等式和 1100 式 (2) 得到。现在把 (6) 乘 $\mathbf1_{\{|Y|\ge p\}}$，再对 $Y$ 积分。$L'(Y')$ 与 $Y$ 独立。第二项用 $g(b_D)\le g(a)\le 2a\alpha$ 和 (3)，贡献至多为
$$
          C a\alpha u(1+1/(a q_0))e^{-125\eta a^2}.
$$
并入 $|X|>B$ 的代价，得到 (2)。整个论证只改变一个独立正态坐标，未要求组内条件协方差非退化。

## 4　合计

将 (2) 对有序组对求和，由 1099 式 (2) 和 1100 式 (1)，
$$
       \mathbb E\Omega\le C e^{-90\eta a^2}
                           \left(\sum_D S_D+\alpha U\right).
$$
由 1098 式 (3)，
$$
            \sum_D S_D\ge (m_0/25)\alpha U e^{-20\sigma^2 a^2}.
$$
由于 $20\sigma^2<\eta$，对充分大 $a$，$\mathbb E\Omega\le\tfrac12\sum_D S_D$。代入 1099 式 (1) 即得本篇式 (1)。若 $U=0$，两个模型事件相同，所有差异项都是零。

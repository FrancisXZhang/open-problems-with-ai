#set document(title:"Gaussian Simes tests at 5% · A finite example",author:"Open Problems with AI",date:datetime(year:2026,month:12,day:13))
#let ink=rgb("#18272c")
#let accent=rgb("#155f60")
#let sub=rgb("#4d6062")
#let linecolor=rgb("#94afaf")
#let root="https://github.com/FrancisXZhang/open-problems-with-ai/blob/main/statistics/gaussian-simes/"
#let url(path, body)=link(root+path)[#text(fill:accent,weight:"medium")[#body]]
#let label(body)=text(size:10pt,fill:sub,font:("Libertinus Serif","Noto Sans CJK SC"))[#body]
#let rule()=line(length:100%,stroke:.4pt+linecolor)
#set page(paper:"a4",margin:(x:22mm,top:22mm,bottom:23mm),
 header:[
   #label[#smallcaps[Open Problems with AI] #h(1fr) Statistics / 统计学 #h(6pt) · #h(6pt) 001]
   #v(-3pt)
   #rule()
 ], footer:[
   #rule()
   #v(-3pt)
   #label[Research draft · 待独立复核 #h(1fr) 13 December 2026 #h(12pt) 1 / 1]
 ])
#set text(font:("Libertinus Serif","Noto Serif CJK SC"),lang:"en",size:12.0pt,fill:ink)
#set par(leading:.68em,spacing:1em)
#text(size:23pt,weight:"bold")[Gaussian Simes tests at 5%]
#linebreak()
#text(size:15pt)[逐对计算会把误报概率与 5% 的差距高估多少？]
#v(7pt)
Let $X,Y,E$ be independent standard normals. Use two-sided $p$-values for the following 1,001 tests. All null hypotheses hold. Write $F$ for the probability that at least one ordered value satisfies $p_((k)) <= 0.05 k/1001$.

取三个独立标准正态变量，按下表构造 1,001 个等权检验。同组的双侧 p 值完全相同，合并后保留各组占比。
#v(2pt)
#table(columns:(1fr,1.34fr,1fr),align:(left,center,right),stroke:(x:none,y:.4pt+linecolor),inset:6pt,
 table.header(label[Group / 组别],label[Statistic / 统计量],label[Copies / 次数]),
 [1],[$X$],[500],
 [2],[$Y$],[500],
 [3],[$(2X+2Y+E)/3$],[1])
#v(4pt)
#block(width:100%,inset:12pt,fill:rgb("#eff5f4"),stroke:(left:1.5pt+accent))[
 #label[Probability of rejection under the global null / 所有原假设成立时的误报概率]
 #v(4pt)
 #align(center)[#text(size:16pt,fill:accent,weight:"bold")[$0.0499646407311607 < F < 0.0499646407311610$]]
 #v(2pt)
 The gap from 5% is about 0.003536 percentage points.\
 误报概率约为 4.996464%，比 5% 低约 0.003536 个百分点。
]
#v(3pt)
#text(weight:"bold",fill:accent)[Pairwise overlap / 逐对重叠] #h(4pt)
Give group $i$ mass $t_i$ equal to 0.05 times its share of the tests. Let $F_(i j)$ use only groups $i,j$ with their masses unchanged. Write $D_2$ for the sum of pair deficits.

各组的名义额度 $t_i$ 为检验占比乘以 5%。每次只保留两组，额度不变，计算这两组的误报概率 $F_(i j)$。将各对的差距相加，得到
$ D_2=sum_(i<j)(t_i+t_j-F_(i j)) approx 0.000063093506. $
$ 1.784355492640 < D_2/(0.05-F) < 1.784355492643 $
Group 3 can cross the threshold at the same time as both larger groups. Adding pair deficits overstates the gap by about 78.44%.

第三组可能同时与两个大组过线。逐对相加会把误报概率与名义水平之间的差距高估约 78.44%。这个比例只描述差距。
#v(1fr)
#rule()
#label[Only this model is covered. The calculation uses interval arithmetic and two quadrature rules. #linebreak()
区间核验仅适用于这个模型，无法据此推断任意 1,001 项的结果。]
#v(4pt)
#url("notebook/268-276/276-five-percent.md")[Derivation / 推导] #h(1fr)
#url("notebook/checks/certify_window_example.py")[Code / 代码] #h(1fr)
#url("notebook/results/window-example-checks.txt")[Bounds / 区间] #h(1fr)
#url("REPRODUCE.md")[Reproduce / 复算]

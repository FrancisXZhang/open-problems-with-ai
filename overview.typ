#set document(title: "Open Problems with AI — Research catalogue", author: "Open Problems with AI", date: datetime(year: 2026, month: 12, day: 13))
#let ink = rgb("#1a252c")
#let accent = rgb("#155f60")
#let sub = rgb("#4d6062")
#let base = "https://github.com/FrancisXZhang/open-problems-with-ai"
#let stats = base + "/blob/main/statistics/gaussian-simes/"
#let url(path, body) = link(path)[#text(fill: accent, weight:"medium")[#body]]
#let label(body) = text(font: ("Libertinus Serif","Noto Sans CJK SC"),size: 10pt,fill: sub)[#body]
#let rule() = line(length: 100%, stroke: .45pt + rgb("#90aaaa"))
#set page(paper:"a4",margin:(x:23mm,top:20mm,bottom:22mm),footer:[
 #rule()
 #label[Open Problems with AI #h(1fr) Research catalogue #h(10pt) 1 / 1]
])
#set text(font:("Libertinus Serif","Noto Serif CJK SC"),size:12.1pt,fill:ink,lang:"en")
#set par(leading:.74em,spacing:1em)
#label[#smallcaps[Open Problems with AI] #h(1fr) 13 December 2026]
#v(4pt)
#text(size:26pt,weight:"bold")[Research catalogue] #h(7pt) #text(size:18pt)[研究目录]
#v(3pt)
#rule()
#v(5pt)
#text(size:15pt,weight:"bold")[Statistics] #h(3pt) #text(size:12pt)[统计学]
#v(4pt)
#grid(columns:(32pt,1fr),gutter:6pt,
  text(fill:accent,size:14pt,weight:"bold")[001],
  [
    #text(size:16pt,weight:"bold")[The two-sided Gaussian Simes inequality]
    #linebreak()
    #text(size:12pt)[双侧高斯 Simes 不等式]
    #v(3pt)
    Can a collection of two-sided Gaussian tests reject too often under the global null? Let $Z$ have standard normal marginals and any joint Gaussian law. Sort $p_i = 2 Phi(-abs(Z_i))$ in increasing order. The question is whether
    $ Pr( exists k in {1, dots, m} : p_((k)) <= (k alpha) / m ) <= alpha $
    holds for every finite $m$, every $0 < alpha < 1$ and every correlation matrix, including singular ones.

    所有原假设都成立时，合并多个双侧高斯检验，误报概率会超过名义水平吗？允许任意正负相关，也允许相关矩阵奇异。
    #v(8pt)
    *Partial results* #h(3pt) #label[局部结论 · 待独立复核]

    Let $sigma_(i j)=sqrt(1-rho_(i j)^2)$. Each row gives a proposed sufficient condition for small $alpha$. The cutoff is unknown.

    以下条件满足一项即可。均要求 $alpha$ 充分小，尚无显式起点。
    #v(3pt)
    #set text(size:12pt)
    #grid(columns:(.89fr,1.12fr),column-gutter:8pt,row-gutter:9pt,align:(left+horizon,left+horizon),
      url(stats+"notebook/262-267/267-two-pass.md")[Any correlation / 任意相关], [$m<=alpha^(-19/20)$],
      url(stats+"notebook/243-separated.md")[Separation / 方向分离], [$m<=alpha^(-21/20), quad sigma_(i j)>=alpha^(1/500) " for " i!=j$],
      url(stats+"notebook/277-282/README.md")[Unequal groups / 不等组重], [#text(size:10.7pt)[$m<=alpha^(-L), quad "fixed" L>=1$ #linebreak() Row and eigenvalue bounds after merging #linebreak() 合并后另需满足行与特征值条件]],
      url(stats+"notebook/288-291/README.md")[Row bound / 逐行条件], [#text(size:10.7pt)[$m<=exp(alpha^(-5 dot 10^(-8)))$ #linebreak() $sum_(j!=i) rho_(i j)^2 <= H$ per row, fixed $H$ #linebreak() 每行非对角相关平方和有固定上界]],
      url(stats+"notebook/262-267/README.md")[Local weight / 邻域总权重], [$min_i abs({j:sigma_(i j)<=10^(-4)}) >= m alpha^(19/20)$])
    #set text(size:12.1pt)
    #v(8pt)
    #label[Supporting material / 核验材料]
    #linebreak()
    #url(base+"/blob/main/preprints/001-gaussian-simes/five-percent.pdf")[5% example / 一页算例] #h(3pt) One model with 1,001 tests and three directions. The general question remains open here.

    5% 算例仅涉及三个不同方向的 1,001 项检验。一般问题仍未解决。
    #v(4pt)
    #url(base+"/blob/main/preprints/001-gaussian-simes/two-passes.pdf")[Outline (PDF)] #h(9pt)
    #url(stats+"notebook/262-267/267-two-pass.md")[中文证明] #h(9pt)
    #url(stats+"REPRODUCE.md")[Checks / 复算] #h(9pt)
    #url(stats+"REFERENCES.md")[References / 文献]
  ])
#v(1fr)
#rule()
#label[The initiator selected the question. OpenAI Codex drafted the mathematics and ran the checks. Credit for earlier results belongs to their authors. #linebreak()
本项目是个人探索。发起人选题，OpenAI Codex 撰写证明草稿并执行核验。已有成果归原作者。]

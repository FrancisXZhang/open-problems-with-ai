#set document(title: "Open Problems with AI — Research catalogue", author: "Open Problems with AI", date: datetime(year: 2026, month: 12, day: 15))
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
#label[#smallcaps[Open Problems with AI] #h(1fr) 15 December 2026]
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

    #url(base+"/blob/main/preprints/001-gaussian-simes/low-dimensions/paper.pdf")[Two-sided Gaussian Simes tests in dimensions three and four]
    #linebreak()
    三项与四项双侧高斯 Simes 检验 · 英文正文与中文证明附录
    #v(6pt)
    #set text(size:11.6pt)
    #grid(columns:(1.14fr,1fr),row-gutter:10pt,column-gutter:9pt,
      [Three tests / 三项任意相关], [$0<alpha<1$],
      [Four tests / 四项任意相关], [$0<alpha<=0.05$ or $0.9999<=alpha<1$],
      [Four, rank at most two / 四项秩至多二], [$0<alpha<1$])
    #v(8pt)
    The article gives the equality cases. The general question remains unresolved here. The formal proofs cover selected statements. The Gaussian arguments await independent review.

    论文给出等号分类。一般问题尚未解决。形式化证明覆盖部分命题，完整高斯论证仍待独立复核。
    #v(6pt)
    #url(stats+"formal/README.md")[Lean and Z3 / 形式化] #h(9pt)
    #url(stats+"REPRODUCE.md")[Checks / 复算] #h(9pt)
    #url(stats+"REFERENCES.md")[References / 文献]
    #v(6pt)
    #url(base+"/blob/main/preprints/001-gaussian-simes/README.md")[Earlier manuscripts / 早期稿件] #h(9pt)
    #url(stats+"notebook/README.md")[Working notes / 研究笔记]
  ])
#v(1fr)
#rule()
#label[The initiator selected the question. OpenAI Codex drafted the mathematics and ran the checks. Credit for earlier results belongs to their authors. #linebreak()
本项目是个人探索。发起人选题，OpenAI Codex 撰写证明草稿并执行核验。已有成果归原作者。]

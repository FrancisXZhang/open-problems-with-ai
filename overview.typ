#set document(title: "Open Problems with AI — Research catalogue", author: "Francis Xiatian Zhang", date: datetime(year: 2026, month: 12, day: 15))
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
#text(size:26pt,weight:"bold")[Research catalogue]
#v(3pt)
#rule()
#v(4pt)
#label[001    /    STATISTICS    /    RESEARCH DRAFT, REVISION 2]
#v(6pt)
#text(size:18pt,weight:"bold")[Two-sided Gaussian Simes tests#linebreak() in dimensions three and four]
#v(3pt)
#text(fill:accent,weight:"medium")[Francis Xiatian Zhang]
#v(6pt)
With every null hypothesis true, how often does the Simes test reject? For a centered Gaussian vector with standard normal marginals and arbitrary correlation matrix, order the two-sided p-values $p_i = 2 Phi(-abs(Z_i))$ from smallest to largest. The proposed bound is
$ Pr( exists k in {1,dots,m} : p_((k)) <= (k alpha) / m ) <= alpha $
#v(5pt)
*Cases covered in the draft*
#v(2pt)
#block(fill:rgb("#eff6f4"), width:100%, inset:12pt)[
 #set text(size:11pt)
 #grid(columns:(1.14fr,1fr), row-gutter:9pt,column-gutter:8pt,
  [Three tests, any correlation matrix], [$0<alpha<1$],
  [Four tests, any correlation matrix], [$0<alpha<=0.05$ or $0.9999<=alpha<1$],
  [Four tests, rank at most two], [$0<alpha<1$])
]
#v(4pt)
The central claim covers all levels for three tests, including singular matrices and mixed signs. In the ranges above, equality occurs precisely when merging identical p-values leaves independent groups.

The general conjecture remains open here. The argument relies on analytic estimates and 17 numerical records. Lean verifies specific statements. Independent review of the full proof is pending.
#v(5pt)
#let article = base + "/blob/main/preprints/001-gaussian-simes/low-dimensions/"
#url(article+"paper.pdf")[Manuscript] #h(8pt)
#url(stats+"REPRODUCE.md")[Reproduce] #h(8pt)
#url(stats+"formal/README.md")[Verification] #h(8pt)
#url(stats+"REFERENCES.md")[References] #h(8pt)
#url(article+"README.md")[Citation]
#v(8pt)
#label[I chose the question and directed this exploration. OpenAI Codex developed the arguments, wrote the paper and code, and ran the checks.]

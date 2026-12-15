#set document(title: "用 AI 探索开放问题", author: "Francis Xiatian Zhang", date: datetime(year: 2026, month: 12, day: 15))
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
 #label[用 AI 探索开放问题 #h(1fr) 研究目录 #h(10pt) 1 / 1]
])
#set text(font:("Libertinus Serif","Noto Serif CJK SC"),size:12.1pt,fill:ink,lang:"zh")
#set par(leading:.74em,spacing:1em)
#label[#smallcaps[用 AI 探索开放问题] #h(1fr) 2026 年 12 月 15 日]
#v(4pt)
#text(size:26pt,weight:"bold")[研究目录]
#v(3pt)
#rule()
#v(4pt)
#label[001　 /　 统计学　 /　 研究草稿第二版]
#v(6pt)
#text(size:18pt,weight:"bold")[三项与四项双侧高斯 Simes 检验]
#v(3pt)
#text(fill:accent,weight:"medium")[Francis Xiatian Zhang]
#v(6pt)
当所有原假设都成立时，Simes 检验会多频繁地误报？设联合高斯向量的各个分量均服从标准正态分布，相关矩阵任意。将双侧 p 值 $p_i = 2 Phi(-abs(Z_i))$ 从小到大排列。希望证明
$ Pr( exists k in {1,dots,m} : p_((k)) <= (k alpha) / m ) <= alpha $
#v(5pt)
*草稿覆盖的范围*
#v(2pt)
#block(fill:rgb("#eff6f4"), width:100%, inset:12pt)[
 #set text(size:11pt)
 #grid(columns:(1.14fr,1fr), row-gutter:9pt,column-gutter:8pt,
  [三项，相关矩阵任意], [$0<alpha<1$],
  [四项，相关矩阵任意], [$0<alpha<=0.05$ 或 $0.9999<=alpha<1$],
  [四项，秩至多为二], [$0<alpha<1$])
]
#v(4pt)
主要结论覆盖三项检验的全部显著性水平，允许奇异矩阵和正负相关混合。在上表所列范围内，等号成立当且仅当合并相同的 p 值后各组独立。

一般猜想仍未在这里解决。论证依赖解析估计与 17 份计算记录，Lean 验证了其中的部分命题。完整证明仍待独立复核。
#v(5pt)
#let article = base + "/blob/main/preprints/001-gaussian-simes/low-dimensions/"
#url(article+"paper.zh-CN.pdf")[阅读论文] #h(8pt)
#url(stats+"REPRODUCE.zh-CN.md")[复算] #h(8pt)
#url(stats+"formal/README.zh-CN.md")[形式化范围] #h(8pt)
#url(stats+"REFERENCES.zh-CN.md")[参考文献] #h(8pt)
#url(article+"README.zh-CN.md")[引用]
#v(8pt)
#label[我选择问题并确定探索方向。OpenAI Codex 完成推导、文章撰写、编程和初步核验。]

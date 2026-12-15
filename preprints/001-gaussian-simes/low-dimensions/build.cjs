// Build the manuscript and its technical appendices directly from reviewed Markdown.
const fs = require("node:fs"), path = require("node:path"), os = require("node:os")
const { pathToFileURL } = require("node:url")
const katex = require("katex"), { chromium } = require("playwright-core")
const md = require("markdown-it")({ html: false, typographer: false })
const root = path.resolve(__dirname, "../../..")
const base = path.resolve(root, "statistics/gaussian-simes/notebook")
const origin = "https://github.com/FrancisXZhang/open-problems-with-ai/"
const dirs = fs.readdirSync(base).filter(d => /^\d+-\d+$/.test(d))
const range = (a,b) => Array.from({length:b+1-a}, (_,i)=>i+a)
const groups = [
  ["A1", "Three tests through 5%", "三项检验从零至 5%", range(561,566), "559-566"],
  ["A2", "Three tests from 5% to 90%", "三项检验从 5% 至 90%", range(573,576), "573-576"],
  ["A3", "Three tests near one", "三项检验从 90% 至一的左邻域", range(567,569), "567-572"],
  ["B", "Four tests through 5%", "四项检验在低水平的边界积分与分类", range(1046,1061), "1046-1062"],
  ["C", "Four tests near one", "四项检验在高水平的投影与余量", [577,578,580,581,582], "577-582"],
  ["D", "Auxiliary calculations", "辅助命题和推导", [39,54,79,86,87,88,790,962,968]]
]
function source(i) {
  for (let dir of dirs) {
    let f = fs.readdirSync(path.join(base,dir)).find(s => s.startsWith(i+"-") && s.endsWith(".md"))
    if (f) return path.join(base,dir,f)
  }
  throw Error(i)
}
function github(f) {
  if (!fs.existsSync(f)) throw Error(f)
  return origin + (fs.statSync(f).isDirectory()?"tree":"blob") + "/main/" +
    path.relative(root,f).split(path.sep).join("/")
}
const included = new Set(groups.flatMap(g=>g[3]))
let equations=0, chinese=false
function chapter(file) {
  let s = fs.readFileSync(file,"utf8").replace(/^\uFEFF/,"")
  // The second theorem of the original high-level note concerns a different event.
  if (!chinese && file.endsWith("567-572/proof.md")) {
    if (!s.includes("## 4. Arbitrarily many") || !s.includes("2. **The last three ranks.")) throw Error(file)
    s=s.slice(0,s.indexOf("## 4. Arbitrarily many"))
      .replace(/^# .*/, "# Three tests at levels from 0.9 to one")
      .replace("1. **Three tests.", "**Three tests.")
      .replace(/2\. \*\*The last three ranks\.\*\*[\s\S]+?(?=We use a common elementary fact)/,"")
  }
  if (!chinese) s=s.replaceAll("中文证明","Source notes")
  // Only the online Markdown uses the language selector.
  s=s.replace(/^.*?\(paper(?:\.zh-CN)?\.md\).*?\n\n/,"")
  if(!chinese && /\p{Script=Han}/u.test(s)) throw Error("Mixed languages in "+file)
  let formulas=[]
  // Keep math out of the Markdown tokenizer (including bars in tables).
  s=s.replace(/\$\$([\s\S]+?)\$\$|\$([^$\n]+?)\$/g, (_,d,i) => {
    let display = d !== undefined
    let tex = (display ? d : i).trim()
    try {
      let h = katex.renderToString(tex,{displayMode:display,output:"html",strict:"ignore",
        throwOnError:true,trust:false,macros:{"\\mathds":"\\mathbb"}})
      formulas.push(h)
    } catch(e) {throw Error(path.basename(file)+" "+e.message+" in "+tex)}
    equations++
    return (display ? "\n\n" : "")+"MATHRENDER"+(formulas.length-1)+"END"+(display?"\n\n":"")
  })
  if (s.includes("$")) throw Error("Unpaired dollar in "+file)
  let out=md.render(s).replace(/href="([^"]+)"/g,(all,url)=>{
    if (/^(https?:|#)/.test(url)) return all
    let [local,anchor]=url.split("#")
    let dest=path.resolve(path.dirname(file),decodeURIComponent(local))
    let m=path.basename(dest).match(/^(\d+)-.*\.md$/)
    if(chinese && m && included.has(+m[1]) && !anchor) return 'href="#note'+m[1]+'"'
    return 'href="'+github(dest)+(anchor?"#"+anchor:"")+'"'
  })
  return out.replace(/<p>MATHRENDER(\d+)END<\/p>/g, (_,n)=>'<div class="display">'+formulas[n]+'</div>')
    .replace(/MATHRENDER(\d+)END/g,(_,n)=>formulas[n])
}
function appendix() {
  let html=""
  for (const [part,title,zh,ids,folder] of groups) {
    const label = (chinese ? "附录 " : "APPENDIX ") + part
    html+='<section id="part'+part+'" class="appendix"><div class="chapter"><b>'+label+'</b>　'+(chinese?zh:title)+'</div>'
    if (chinese) {
      for (const n of ids) {
        const file=source(n)
        html+='<article id="note'+n+'">'+chapter(file).replace("</h1>",' <a class="src" href="'+github(file)+'">↗</a></h1>')+'</article>'
      }
    } else if (folder) {
      html+='<article>'+chapter(path.join(base,folder,"proof.md"))+'</article>'
    } else {
      html+='<article>'+chapter(path.join(__dirname,"auxiliary.md"))+'</article>'
    }
    html+="</section>"
  }
  return html
}
const read = f=>fs.readFileSync(path.join(__dirname,f),"utf8")
async function build(zh) {
  chinese=zh
  equations=0
  const stem=zh?"paper.zh-CN":"paper"
  const title=read(stem+".md").match(/^# (.+)$/m)[1]
  // Generate local destinations, so navigation also works in an offline copy.
  const items = zh ?
    [["1","定理"],["2","文献比较"],["4","三项检验"],["8","四项检验"],["10","平面情形"],["15","复算"],["16","参考资料"]] :
    [["1","Theorems"],["2","Prior work"],["4","Three tests"],["8","Four tests"],["10","Planar case"],["15","Checks"],["16","References"]]
  const jump = (id,text)=>'<a href="#'+id+'">'+text+'</a>'
  const nav = '<nav><div>'+items.map(([i,t])=>jump("s"+i,t)).join("　")+'</div><div>'+
    (zh?"技术附录":"Appendices")+'　'+groups.map(([part])=>jump("part"+part,part)).join("　")+'</div></nav>'
  let count=0
  const body=chapter(path.join(__dirname,stem+".md")).replace(/<h2>(\d+)　/g,(_,n)=>{
    if (+n!==++count) throw Error("Section order")
    return (n==="1"?nav:"")+'<h2 id="s'+n+'">'+jump("s"+n,n)+'　'
  })
  if(count!==16) throw Error("Section count")
  const main='<main>'+body+'</main>'
  const supplement=appendix()
  console.log(stem, equations+" formulas")
  if(process.argv.includes("--check")) return
  const css=pathToFileURL(require.resolve("katex/dist/katex.min.css")).href
  const tmp=fs.mkdtempSync(path.join(os.tmpdir(),"simes-print-"))
  let browser
  try {
    browser=await chromium.launch({executablePath: process.env.CHROME || "/usr/bin/google-chrome",
      headless:true, args:["--disable-background-networking","--disable-extensions"]})
    let page=await browser.newPage()
    await page.route(/^https?:/, route => route.abort())
    await page.emulateMedia({media:"print"})
    const html='<!doctype html><html lang="'+(zh?'zh-CN':'en')+'" ><meta charset="utf-8">'+
      '<title>'+title+'</title>'+
      '<link rel="stylesheet" href="'+css+'"><style>'+read("print.css")+'</style><body>'+
      main+supplement+'</body></html>'
    let file=path.join(tmp,"paper.html")
    fs.writeFileSync(file,html)
    await page.goto(pathToFileURL(file).href)
    let info=await page.evaluate(async()=>{
      await document.fonts.ready
      let min=1, changed=0
      for(let d of document.querySelectorAll(".display")){
        let w=d.clientWidth
        if(d.scrollWidth>w+1){
          let r=.986*w/d.scrollWidth
          min=Math.min(min,r)
          d.style.fontSize=r+"em"
          changed++
        }
      }
      await document.fonts.ready
      let wide=[...document.querySelectorAll("p,div.display,li,table,pre,h1,h2,h3")].filter(
        d=>d.scrollWidth>d.clientWidth+3 || d.getBoundingClientRect().right > document.body.clientWidth+5)
      return [changed,min,wide.map(d=>d.innerText.slice(0,52)),document.querySelectorAll("a").length]
    })
    console.log("resizes, minimum scale, overflow, links",info)
    if (info[1]<0.63 || info[2].length) throw Error("Check formula widths")
    const mark='style="font:8pt Liberation Sans, sans-serif;display:flex;justify-content:space-between;width:100%;margin:0 22mm;color:#39565e"'
    const pdf=path.join(tmp,"paper.pdf")
    const header=zh?["用 AI 探索开放问题　 /　 001","高斯 Simes 检验　 ·　 研究草稿"]:["OPEN PROBLEMS WITH AI　 /　 001","GAUSSIAN SIMES TESTS　 ·　 RESEARCH DRAFT"]
    const footer=zh?"2026 年 12 月 15 日　 /　 第二版　 /　 待独立复核":"15 DECEMBER 2026　 /　 REVISION 2　 /　 INDEPENDENT REVIEW PENDING"
    await page.pdf({path:pdf,format:"A4",outline:true,
      printBackground:true,displayHeaderFooter:true,margin:{top:"22mm",bottom:"22mm",left:"22mm",right:"22mm"},
      headerTemplate:'<div '+mark+'><span>'+header[0]+'</span><span>'+header[1]+'</span></div>',
      footerTemplate:'<div '+mark+'><span>'+footer+'</span><span><span class="pageNumber"></span>　 /　 <span class="totalPages"></span></span></div>'})
    const bookmarks=await page.evaluate(()=>Array.from(
      document.querySelectorAll("main h2, .appendix > .chapter"),
      el=>[el.id || el.parentNode.id, el.textContent.trim()]))
    require("node:child_process").execFileSync(process.env.PYTHON || "python3",[
      path.join(__dirname,"pdf_metadata.py"),pdf,path.join(__dirname,stem+".pdf"),title,JSON.stringify(bookmarks)])
  } finally {
    if(browser) await browser.close()
    fs.rmSync(tmp,{recursive:true,force:true})
  }
}
build(false).then(()=>build(true)).catch(err=>{console.error(err);process.exitCode=1})

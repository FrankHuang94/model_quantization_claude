// Build the print PDF of the Simplified Chinese edition.
//   npm install markdown-it mermaid playwright @fontsource/noto-serif-sc @fontsource/noto-sans-sc
//                                                     (in the repo root, or set NODE_PATH)
//   node assets/scripts/pdf/build_zh_pdf.mjs [output.pdf]
// Needs python3 with PyMuPDF (reads the page numbers for the contents list). The @fontsource packages hold
// TrueType builds of Noto; Chromium would embed the system's OpenType/CFF versions as Type 3 fonts, which
// some print shops reject.
import fs from 'node:fs';
import path from 'node:path';
import { createRequire } from 'node:module';
import { execFileSync } from 'node:child_process';
import { fileURLToPath, pathToFileURL } from 'node:url';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(HERE, '../../..');
const ZH = path.join(ROOT, 'zh-CN');
const OUT = path.resolve(process.argv[2] || path.join(ZH, 'edge-ai-quantization-reference-zh-CN.pdf'));
const REPO = 'https://github.com/FrankHuang94/model_quantization_claude';
const BLOB = REPO + '/blob/claude/model-quantization-db-setup-ev8ega/';
const UPDATED = '2026 年 12 月 29 日';
const nodeRequire = createRequire(import.meta.url);
const where = [...(process.env.NODE_PATH || '').split(path.delimiter).filter(Boolean), process.cwd()];
const resolve = name => nodeRequire.resolve(name, { paths: where });
const MarkdownIt = nodeRequire(resolve('markdown-it'));
const { chromium } = nodeRequire(resolve('playwright'));
const fontCss = ['noto-serif-sc/400.css', 'noto-serif-sc/700.css', 'noto-sans-sc/400.css', 'noto-sans-sc/500.css', 'noto-sans-sc/700.css']
  .map(f => { const [pkg, file] = f.split('/'); return `<link rel="stylesheet" href="${pathToFileURL(path.join(path.dirname(resolve(`@fontsource/${pkg}/package.json`)), file)).href}">`; }).join('');
const mermaidJs = path.join(path.dirname(resolve('mermaid/package.json')), 'dist/mermaid.min.js');

const SHAPE = {   // square marks stay distinguishable in black-and-white print
  '🟢': '<svg class="m" viewBox="0 0 10 10"><rect x=".6" y=".6" width="8.8" height="8.8" fill="#2f7d4f" stroke="#2f7d4f" stroke-width="1.2"/></svg>',
  '🟡': '<svg class="m" viewBox="0 0 10 10"><rect x=".6" y=".6" width="8.8" height="8.8" fill="#fff" stroke="#a8690a" stroke-width="1.2"/><rect x=".6" y=".6" width="4.4" height="8.8" fill="#a8690a"/></svg>',
  '🔴': '<svg class="m" viewBox="0 0 10 10"><rect x=".9" y=".9" width="8.2" height="8.2" fill="#fff" stroke="#b3263b" stroke-width="1.6"/></svg>',
};
const esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
const symbols = h => h.replace(/🟢|🟡|🔴/gu, c => SHAPE[c]).replace(/⚠\uFE0F?/gu, '<span class="warn">⚠</span>');
const plain = s => s.replace(/<[^>]+>/g, '').trim();

const headings = [];
function chapter(file) {
  const nn = file.slice(0, 2);
  let text = fs.readFileSync(path.join(ZH, 'sections', file), 'utf8');
  text = text.replace(/^> 中文译文，仅供参考.*\n+(?:<!-- -->\n+)?/m, '').replace(/\n(?:---\s*\n+)?\*(?:下一章|全书完)[^\n]*\s*$/, '\n');
  const md = new MarkdownIt({ html: true, linkify: false });
  const notes = [];
  let fig = 0, h2 = 0;
  md.renderer.rules.link_open = (t, i, o, env, self) => {
    let href = decodeURI(t[i].attrGet('href'));
    env.stack = env.stack || [];
    const sec = href.match(/^\.\/(\d\d)-[^#]*\.md/);
    if (sec) { env.stack.push(null); return `<a href="#ch-${sec[1]}">`; }
    if (!/^https?:/.test(href)) href = BLOB + path.relative(ROOT, path.resolve(ZH, 'sections', href));
    let k = notes.indexOf(href); if (k < 0) k = notes.push(href) - 1;
    env.stack.push(k + 1);
    return `<a href="${esc(href)}">`;
  };
  md.renderer.rules.link_close = (t, i, o, env) => { const n = env.stack.pop(); return '</a>' + (n ? `<sup class="fn">[${n}]</sup>` : ''); };
  md.renderer.rules.image = (t, i) => {
    const src = pathToFileURL(path.resolve(ZH, 'sections', t[i].attrGet('src'))).href;
    return `<figure><img src="${src}"><figcaption>图 ${+nn}-${++fig}　${esc(t[i].content)}</figcaption></figure>`;
  };
  md.renderer.rules.fence = (t, i) => t[i].info.trim() === 'mermaid'
    ? `<figure class="diagram"><pre class="mermaid">${esc(t[i].content)}</pre></figure>` : `<pre><code>${esc(t[i].content)}</code></pre>`;
  let html = md.render(text, {});
  html = html.replace(/<p>(<figure>[\s\S]*?<\/figure>)<\/p>/g, '$1');
  html = html.replace(/<(h[12])>([\s\S]*?)<\/\1>/g, (_, tag, inner) => {
    if (tag === 'h1') {
      const title = plain(inner).replace(/^\d\d\.\s*/, '');
      headings.push({ level: 1, id: `ch-${nn}`, title, no: nn });
      return `<h1 id="ch-${nn}"><span class="no">第 ${nn} 章</span>${title}</h1>`;
    }
    const id = `ch-${nn}-${++h2}`; headings.push({ level: 2, id, title: plain(inner) });
    return `<h2 id="${id}">${inner}</h2>`;
  });
  html = html.replace(/<table>[\s\S]*?<\/table>/g, tb => {
    const rows = [...tb.matchAll(/<tr>([\s\S]*?)<\/tr>/g)].map(r => [...r[1].matchAll(/<t[hd][^>]*>([\s\S]*?)<\/t[hd]>/g)].map(c => plain(c[1])));
    const n = rows[0].length;
    const sym = [...Array(n).keys()].map(j => j > 0 && rows.slice(1).every(r => /^[●◐—🟢🟡🔴⚠\uFE0F\s]*$/u.test(r[j] || '')));
    tb = tb.replace(/<tr>([\s\S]*?)<\/tr>/g, (_, r) => { let j = 0; return '<tr>' + r.replace(/<(t[hd])>/g, (m, c) => sym[j++] ? `<${c} class="sym">` : m) + '</tr>'; });
    return tb.replace('<table>', `<table class="${n >= 7 ? 'w7' : n === 6 ? 'w6' : ''}">`);
  });
  html = html.replace(/<!-- BEGIN GENERATED TABLE -->([\s\S]*?)<!-- END GENERATED TABLE -->/, `<div class="land" style="page:land${nn}">$1</div>`);
  if (notes.length) html += `<section class="endnotes"><h2 data-skip>本章链接</h2><ol>${notes.map(u => `<li>${esc(u)}</li>`).join('')}</ol></section>`;
  const h = headings.findLast(x => x.level === 1);
  const head = `第 ${nn} 章　${h.title}`;
  const box = `font: 500 7.8pt "Noto Sans SC"; color: #5b6b7a;`;
  const furniture = side => side === 'left'
    ? `@top-left{content:"${head}";${box}} @bottom-left{content:counter(page);${box}}`
    : `@top-right{content:"边缘 AI 模型量化技术参考";${box}} @bottom-right{content:counter(page);${box}}`;
  let css = `@page p${nn}:left{${furniture('left')}} @page p${nn}:right{${furniture('right')}}`;
  if (html.includes(`land${nn}`)) css += `@page land${nn}{size:A4 landscape;margin:18mm 16mm 19mm;@top-left{content:"${head}";${box}}@bottom-right{content:counter(page);${box}}}`;
  return { css, html: `<section class="chapter" style="page:p${nn}">${symbols(html)}</section>` };
}

const files = fs.readdirSync(path.join(ZH, 'sections')).filter(f => /^\d\d-.*\.md$/.test(f)).sort();
const chapters = files.map(chapter);
const toc = pages => headings.map((h, i) => `<div class="l${h.level}"><a href="#${h.id}"><span>${h.level === 1 ? `${h.no}　` : ''}${symbols(esc(h.title))}</span><span class="d"></span><span class="n">${pages ? pages[i] : '000'}</span></a></div>`).join('');
const front = pages => `
<section class="cover"><div class="t">边缘 AI 模型量化<br>技术参考</div>
<div class="s">量化技术与数值格式、软硬件协同设计、<br>芯片厂商路线图、研究机构与初创公司</div>
<div class="tag">简体中文译本 · 仅供参考</div>
<div class="b">内容更新至 ${UPDATED}<br>英文原文与数据：${REPO.replace('https://', '')}</div></section>
<section class="front" style="page:front"><h1>阅读说明</h1>
<p>本册是英文技术参考资料 <span lang="en">Model Quantization for Edge AI</span> 的简体中文译本，仅供参考。译文与英文版如有出入，以英文版为准。英文版首次发布于 2026 年 7 月 23 日，更新于 ${UPDATED}；勘误与更新记录见项目中的 CHANGELOG.md。</p>
<h3>成熟度与置信度标记</h3>
<table class="legend"><thead><tr><th>标记</th><th>名称</th><th>含义</th></tr></thead><tbody>
<tr><td>🟢</td><td>已量产</td><td>已在出货芯片、应用或广泛使用的模型中大规模部署</td></tr>
<tr><td>🟡</td><td>仅 SDK 可用</td><td>SDK、工具包或研究代码已提供，实际采用有限或未经证实</td></tr>
<tr><td>🔴</td><td>仅研究</td><td>只见于论文或原型</td></tr>
<tr><td>⚠️</td><td>置信度标记</td><td>路线图、未发布硬件，或未经独立验证的厂商宣称</td></tr></tbody></table>
<p>部分表格用 ●、◐、— 表示硬件对精度格式的支持情况，其含义以该表图例为准，与上述成熟度标记无关。</p>
<h3>数据与图表</h3>
<p>厂商给出的性能数字（如 TOPS 或“提升 X%”）均为厂商宣称，除非另有说明，未经独立验证。标题注明“示意图，非实测”的图表只表示趋势；注明“编者评分”或“编者选取”的图表反映编者判断。</p>
<h3>链接</h3>
<p>正文中的上标数字（如 <sup class="fn">[3]</sup>）对应各章末尾“本章链接”中的网址。电子版中的链接可直接点击。产品、方法与论文名称保留英文，术语的中英文对照见第 17 章。</p></section>
<section class="front toc" style="page:front"><h1>目录</h1>${toc(pages)}</section>`;
const html = pages => `<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><title>边缘 AI 模型量化技术参考（简体中文译本）</title>
${fontCss}<style>${fs.readFileSync(path.join(HERE, 'print.css'), 'utf8')}${chapters.map(c => c.css).join('')}</style></head><body>${symbols(front(pages))}${chapters.map(c => c.html).join('')}</body></html>`;

const tmp = fs.mkdtempSync(path.join(process.env.TMPDIR || '/tmp', 'zhpdf-'));
const browser = await chromium.launch();
let diagrams = null;
async function print(pages, file) {
  const page = await browser.newPage();
  const src = path.join(tmp, 'book.html');
  fs.writeFileSync(src, html(pages));
  await page.goto(pathToFileURL(src).href);
  await page.evaluate(async () => {                      // load every subset the text needs before measuring
    const text = [...new Set(document.body.textContent)].join('');
    for (const f of ['400 10px "Noto Serif SC"', '700 10px "Noto Serif SC"', '400 10px "Noto Sans SC"', '500 10px "Noto Sans SC"', '700 10px "Noto Sans SC"']) await document.fonts.load(f, text);
    await document.fonts.ready;
  });
  if (!diagrams) {
    await page.addScriptTag({ path: mermaidJs });
    diagrams = await page.evaluate(async () => {
      const setup = wrap => mermaid.initialize({ startOnLoad: false, theme: 'neutral', fontFamily: '"Noto Sans SC"', markdownAutoWrap: true,
        flowchart: { useMaxWidth: false, nodeSpacing: 14, rankSpacing: 19, padding: 6, wrappingWidth: wrap, subGraphTitleMargin: { top: 3, bottom: 9 } }, themeVariables: { fontSize: '14px' } });
      await document.fonts.ready;
      const out = [];
      const W = 625, H = 780;                             // printable box in CSS px
      const flip = s => s.replace(/^(\s*(?:flowchart|graph)\s+)(LR|RL|TD|TB)/m, (_, a, d) => a + (/LR|RL/.test(d) ? 'TB' : 'LR'))
        .replace(/^(\s*direction\s+)(LR|RL|TD|TB)/gm, (_, a, d) => a + (/LR|RL/.test(d) ? 'TB' : 'LR'));
      for (const [i, el] of [...document.querySelectorAll('pre.mermaid')].entries()) {
        // try the diagram as written, with its direction swapped, and rotated on the page; keep the most legible
        const cand = [];
        for (const [j, src] of [el.textContent, flip(el.textContent)].entries()) {
          if (j && src === el.textContent) continue;
          for (const wrap of [200, 130, 96]) {
            setup(wrap);
            const { svg } = await mermaid.render(`mm${i}x${j}w${wrap}`, src);
            const [, , w, h] = svg.match(/viewBox="([^"]+)"/)[1].split(/\s+/).map(Number);
            const pref = (j ? 0.9 : 1) * (wrap === 200 ? 1 : wrap === 130 ? 0.96 : 0.9);
            cand.push({ svg, w, h, rot: false, k: Math.min(W / w, H / h, 0.86), pref });
            cand.push({ svg, w, h, rot: true, k: Math.min(H / w, W / h, 0.86), pref: pref * 0.7 });
          }
        }
        out.push(cand.sort((a, b) => b.k * b.pref - a.k * a.pref)[0]);
      }
      return out;
    });
  }
  await page.evaluate(list => {
    document.querySelectorAll('pre.mermaid').forEach((el, i) => {
      const { svg, w, h, rot, k } = list[i];
      const d = document.createElement('div'); d.innerHTML = svg; const s = d.querySelector('svg');
      s.setAttribute('width', w * k); s.setAttribute('height', h * k); s.style.maxWidth = 'none';
      if (rot) {
        d.style.cssText = `position:relative;width:${h * k}px;height:${w * k}px;margin:0 auto`;
        s.style.cssText = `position:absolute;left:0;top:0;max-width:none;transform-origin:0 0;transform:rotate(-90deg) translateX(-${w * k}px)`;
      }
      el.replaceWith(d);
    });
  }, diagrams);
  await page.evaluate(() => Promise.all([...document.images].map(i => i.decode())));
  const scales = diagrams.map(d => d.k.toFixed(2) + (d.rot ? 'r' : ''));
  await page.pdf({ path: file, preferCSSPageSize: true, printBackground: true, outline: true, tagged: true });
  await page.close();
  return scales;
}
const PY = `import sys,json,pymupdf
d=pymupdf.open(sys.argv[1]); print(json.dumps([d.page_count,[[l,t,p] for l,t,p in d.get_toc()]]))`;
const outline = f => JSON.parse(execFileSync('python3', ['-c', PY, f], { maxBuffer: 1 << 26 }).toString());
function locate(file) {
  const [count, items] = outline(file); let k = 0;
  const norm = s => s.replace(/[\s\u3000⚠\uFE0F🟢🟡🔴]/gu, '');
  const pages = headings.map(h => {
    const want = norm((h.level === 1 ? `第${h.no}章` : '') + h.title);
    // Chromium repeats part of a heading's text in the outline when the heading starts a page
    while (k < items.length && !(items[k][0] === h.level && norm(items[k][1]).endsWith(want))) k++;
    if (k >= items.length) throw new Error('heading not found in PDF outline: ' + h.title);
    return items[k++][2];
  });
  return { count, pages };
}
const first = path.join(tmp, 'pass1.pdf');
const scales = await print(null, first);
const a = locate(first);
await print(a.pages, OUT);
const b = locate(OUT);
// replace the browser's outline with clean bookmarks and set the document properties
const marks = headings.map((h, i) => [h.level, (h.level === 1 ? `第 ${h.no} 章　` : '') + h.title.replace(/🟢|🟡|🔴|⚠\uFE0F?/gu, '').trim(), b.pages[i]]);
execFileSync('python3', ['-c', `import sys,json,os,pymupdf
d=pymupdf.open(sys.argv[1]); d.set_toc(json.loads(sys.stdin.read()))
d.set_metadata({"title":"边缘 AI 模型量化技术参考（简体中文译本，仅供参考）","subject":"Model Quantization for Edge AI, Simplified Chinese translation","creator":"build_zh_pdf.mjs","producer":"Chromium / PyMuPDF"})
d.set_page_labels([]) ; d.save(sys.argv[1]+".tmp", garbage=3, deflate=True); d.close(); os.replace(sys.argv[1]+".tmp", sys.argv[1])`, OUT],
  { input: JSON.stringify([[1, '阅读说明', 2], [1, '目录', 3], ...marks]) });
await browser.close();
if (JSON.stringify(a.pages) !== JSON.stringify(b.pages)) throw new Error('page numbers moved between passes');
console.log(`${path.relative(ROOT, OUT)}: ${b.count} pages, ${(fs.statSync(OUT).size / 1e6).toFixed(1)} MB; diagram scales ${scales.join(' ')}`);

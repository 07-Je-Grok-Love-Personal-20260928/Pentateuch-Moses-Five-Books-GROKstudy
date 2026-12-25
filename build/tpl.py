# -*- coding: utf-8 -*-
import html as _h
VERSION='v6.0.0'; DATE='2026-12-25'; TAG='v6.0.0-20261225'
SLUG='pentateuch-20261225-v6-grokstudy'
PAGES=[('index.html','🏠','总览'),('genesis.html','🌅','创世记'),('exodus.html','🔥','出埃及记'),('leviticus.html','🐑','利未记'),('numbers.html','🏕️','民数记'),('deuteronomy.html','📜','申命记'),
('covenant.html','🤝','圣约神学'),('atlas.html','🗺️','地图·时间线'),('creeds.html','✝️','三大信经'),('confessions.html','📚','信条与五经'),('memory.html','🧠','记忆中心'),('sources.html','🔗','来源')]
def page(fn,title,desc,hero,body,bk=None):
    nav=''.join(f'<a href="{f}"{" class=on" if f==fn else ""} title="{t}">{i} <span>{t}</span></a>' for f,i,t in PAGES)
    idx=[p[0] for p in PAGES].index(fn)
    prv=PAGES[idx-1] if idx>0 else None; nxt=PAGES[idx+1] if idx<len(PAGES)-1 else None
    pager='<nav class="pager">'+(f'<a href="{prv[0]}"><small>← 上一页</small>{prv[1]} {prv[2]}</a>' if prv else '<span></span>')+(f'<a class="nx" href="{nxt[0]}"><small>下一页 →</small>{nxt[1]} {nxt[2]}</a>' if nxt else '')+'</nav>'
    return f'''<!doctype html><html lang="zh-CN" data-theme="dark"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{_h.escape(title)} · 摩西五经 GROKstudy</title><meta name="description" content="{_h.escape(desc)}">
<meta name="theme-color" content="#0d1430"><link rel="icon" href="data:image/svg+xml,<svg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 100 100%22><text y=%22.9em%22 font-size=%2290%22>📜</text></svg>">
<link rel="stylesheet" href="assets/site.css?v={VERSION}"><link rel="stylesheet" href="assets/mmap.css?v={VERSION}"><meta name="view-transition" content="same-origin">
<script>try{{var t=localStorage.getItem('p5-theme');if(t)document.documentElement.dataset.theme=t;var w=localStorage.getItem('p5-tocw');if(w){{var n=+w;if(n>=200&&n<=800)document.documentElement.style.setProperty('--toc',n+'px')}}}}catch(e){{}}</script></head>
<body><a class="skip-link" href="#main">跳到正文</a><div class="clouds" aria-hidden="true"><i></i><i></i><i></i></div><header class="top"><button class="tb" data-a="toc" aria-label="显示/隐藏目录" title="目录（快捷键 T）">☰</button>
<a class="brand" href="index.html"><b>摩西五经</b><small>GROKstudy · 欧陆改革宗</small></a><nav class="pnav" aria-label="页面">{nav}</nav>
<button class="tb" data-a="search" title="全站搜索（快捷键 /）" aria-label="全站搜索">🔍</button><button class="tb" data-a="focus" title="只看重点/难点/基督卡片" aria-label="只看重点">🎯</button><button class="tb" data-a="fs" data-v="-1" aria-label="缩小字号">A-</button><button class="tb" data-a="fs" data-v="1" aria-label="放大字号">A+</button><button class="tb" data-a="theme" aria-label="切换明暗主题">🌓</button></header>
<div class="prog"></div><aside class="toc" aria-label="目录"><div class="toc-hd"><h4>📑 目录</h4><button class="tb" data-a="toc-all" title="全部展开或折叠" aria-label="全部展开或折叠">↕</button><button class="tb" data-a="toc" style="width:30px;height:30px;font-size:14px" aria-label="收起目录">⟨</button></div>
<input id="tocq" type="search" placeholder="🔍 筛选目录…" aria-label="筛选目录"><nav class="tocnav"><ol id="tocl"></ol></nav>
<div class="toc-resizer" role="separator" aria-orientation="vertical" aria-label="拖动以调整目录宽度" tabindex="0"></div></aside><div class="scrim"></div>
<main id="main" tabindex="-1"{(" data-bk=""+bk+""" if bk else "")}><div class="hero">{hero}</div>{body}{pager}
<footer>📜 摩西五经 · 欧陆改革宗深度解读 · <span class="ver">{SLUG}</span> · {VERSION}（{DATE}，北京时间 UTC+8） · 资料说明见本页底部 · <a href="sources.html">来源与核对</a> · 快捷键 T 目录 / 搜索</footer></main>
<button class="totop" aria-label="回到顶部">↑</button>
<div class="srch-modal" id="srch-modal" role="dialog" aria-modal="true" aria-label="全站搜索" hidden>
<div class="srch-box"><div class="srch-hd"><input id="srch-in" type="search" placeholder="🔍 搜索全站：章节、人物、术语、神学主题、经文（如：他玛、赎罪日、hesed、创15）…" autocomplete="off" aria-label="全站搜索关键词"><button type="button" class="tb" data-srch-close aria-label="关闭搜索">✕</button></div>
<div class="srch-meta" id="srch-meta">输入关键词即可实时搜索全站 12 页与 187 章导读</div>
<div class="srch-res" id="srch-res" role="listbox"></div></div></div>
<div class="svg-lb" id="svg-lb" role="dialog" aria-modal="true" aria-label="示意图放大查看" hidden>
<div class="svg-lb-bar"><b id="svg-lb-title">示意图</b><div class="svg-lb-ctrls"><button type="button" data-lb="out" aria-label="缩小">－</button><span id="svg-lb-pct">100%</span><button type="button" data-lb="in" aria-label="放大">＋</button><button type="button" data-lb="reset" aria-label="重置缩放">重置</button><button type="button" data-lb="close" aria-label="关闭">✕</button></div></div>
<div class="svg-lb-stage" id="svg-lb-stage"><div class="svg-lb-inner" id="svg-lb-inner"></div></div>
<div class="svg-lb-hint">提示：双指捏合或滚轮缩放 · 拖动平移 · Esc 关闭</div></div>
<script src="assets/site.js?v={VERSION}" defer></script><script src="assets/verse.js?v={VERSION}" defer></script><script src="assets/mmap.js?v={VERSION}" defer></script></body></html>'''

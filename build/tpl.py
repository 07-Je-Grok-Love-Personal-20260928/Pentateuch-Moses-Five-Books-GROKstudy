# -*- coding: utf-8 -*-
import html as _h

VERSION = 'v7.0.0'
DATE = '2026-12-26'
TAG = 'v7.0.0-20261226'
SLUG = 'pentateuch-20261226-v7-grokstudy'

PAGES = [
    ('index.html', '📜', '摩西五经'),
    ('genesis.html', '🌅', '创世记'),
    ('exodus.html', '🔥', '出埃及记'),
    ('leviticus.html', '🐑', '利未记'),
    ('numbers.html', '🏕️', '民数记'),
    ('deuteronomy.html', '⚖️', '申命记'),
    ('covenant.html', '🤝', '圣约神学'),
    ('creeds.html', '✝️', '三大信经'),
    ('confessions.html', '📚', '信条与五经'),
    ('atlas.html', '🗺️', '地图·时间线'),
    ('memory.html', '🧠', '记忆中心'),
    ('sources.html', '🔗', '导读与来源'),
]

NAV_GROUPS = [
    ('①', '📜', '摩西五经', [
        ('1.1', 'index.html', '📜', '摩西五经', '全景 · 故事线 · 基督预表'),
        ('1.2', 'genesis.html', '🌅', '创世记', '创造 · 堕落 · 应许 · 50章'),
        ('1.3', 'exodus.html', '🔥', '出埃及记', '救赎 · 西奈立约 · 会幕 · 40章'),
        ('1.4', 'leviticus.html', '🐑', '利未记', '五祭 · 赎罪日 · 节期 · 27章'),
        ('1.5', 'numbers.html', '🏕️', '民数记', '旷野 · 试炼 · 保守 · 36章'),
        ('1.6', 'deuteronomy.html', '⚖️', '申命记', '圣约更新 · 示玛 · 34章'),
    ]),
    ('②', '🤝', '圣约与认信', [
        ('2.1', 'covenant.html', '🤝', '圣约神学', '三约 · 律法三重区分 · 神的名字'),
        ('2.2', 'creeds.html', '✝️', '三大信经', '使徒 · 尼西亚 · 亚他那修'),
        ('2.3', 'confessions.html', '📚', '信条与五经', '三项联合信条 · 十诫感恩对照'),
    ]),
    ('③', '🗺️', '地理与记忆', [
        ('3.1', 'atlas.html', '🗺️', '地图·时间线', '多源底图 · 情景图 · 总年表'),
        ('3.2', 'memory.html', '🧠', '记忆中心', '五指法 · 记忆卡 · 综合测验'),
    ]),
    ('④', '🔗', '导读与来源', [
        ('4.1', 'sources.html', '🔗', '导读与来源', '阅读指南 · 术语表 · 原文核对'),
    ]),
]

THEMES = [
    ('dark', '🌌', '星空深蓝', '经典夜读', '#070b1a', '#f5c451', '#e8ecf8'),
    ('light', '🌅', '晨曦米白', '明亮柔和', '#f6f3ec', '#9a6200', '#1a1f36'),
    ('jade', '🍃', '翡翠清新', '清爽护眼', '#edf8f2', '#047650', '#0d2a21'),
    ('amber', '☀️', '暖阳琥珀', '温暖纸感', '#fbf3e4', '#a15800', '#2a1c0c'),
    ('contrast', '🔆', '高对比护眼', '最大对比度', '#090908', '#ffd400', '#fffaf0'),
]

def _find_meta(fn):
    for gn, gi, gt, items in NAV_GROUPS:
        for pn, f, pi, pt, ps in items:
            if f == fn:
                return gn, gi, gt, pn, pi, pt
    return '①', '📜', '摩西五经', '1.1', '📜', '摩西五经'

def page(fn, title, desc, hero, body, bk=None):
    gn, gi, gt, pn, pi, pt = _find_meta(fn)
    # Top grouped dropdown nav
    nav_parts = []
    site_links = []
    for gnum, gico, gtitle, items in NAV_GROUPS:
        is_g_on = any(f == fn for _, f, _, _, _ in items)
        links = ''.join(
            f'<a href="{f}" class="{"on" if f == fn else ""}">'
            f'<span class="pn">{pnum}</span><span class="pi">{pico}</span>'
            f'<span class="pt"><b>{ptitle}</b><small>{psub}</small></span></a>'
            for pnum, f, pico, ptitle, psub in items
        )
        nav_parts.append(
            f'<div class="ng{" on" if is_g_on else ""}">'
            f'<button type="button" class="ngb" aria-haspopup="true" aria-expanded="false">'
            f'<span class="gn">{gnum}</span><span class="gi">{gico}</span><span>{gtitle}</span><i>▾</i></button>'
            f'<div class="ndd" role="menu"><b class="ndh">{gnum} {gico} {gtitle}</b>{links}</div></div>'
        )
        site_links.append(
            f'<div class="tsg"><b>{gnum} {gico} {gtitle}</b>' +
            ''.join(f'<a href="{f}" class="{"on" if f == fn else ""}"><span>{pnum}</span>{pico} {ptitle}</a>'
                    for pnum, f, pico, ptitle, _ in items) + '</div>'
        )
    nav_html = ''.join(nav_parts)
    site_switcher = ''.join(site_links)

    theme_btns = ''.join(
        f'<button type="button" data-theme="{tid}" style="--sw:{bg};--sa:{ac};--si:{fg}" aria-label="{name}">'
        f'<span class="tpv" aria-hidden="true"><i></i><em></em></span>'
        f'<b>{ico} {name}</b><small>{sub}</small></button>'
        for tid, ico, name, sub, bg, ac, fg in THEMES
    )

    idx = [p[0] for p in PAGES].index(fn)
    prv = PAGES[idx - 1] if idx > 0 else None
    nxt = PAGES[idx + 1] if idx < len(PAGES) - 1 else None
    pager = (
        '<nav class="pager" aria-label="上下页导航">'
        + (f'<a href="{prv[0]}"><small>← 上一页</small>{prv[1]} {prv[2]}</a>' if prv else '<span></span>')
        + (f'<a class="nx" href="{nxt[0]}"><small>下一页 →</small>{nxt[1]} {nxt[2]}</a>' if nxt else '')
        + '</nav>'
    )
    crumb = (
        f'<nav class="crumb" aria-label="位置导航">'
        f'<a href="index.html">📜 摩西五经</a><i>›</i>'
        f'<span>{gn} {gi} {gt}</span><i>›</i>'
        f'<b>{pn} {pi} {pt}</b></nav>'
    )
    fab_prv = f'<a class="fb" href="{prv[0]}" data-tip="上一页 · {prv[2]}" aria-label="上一页：{prv[2]}">‹</a>' if prv else ''
    fab_nxt = f'<a class="fb" href="{nxt[0]}" data-tip="下一页 · {nxt[2]}" aria-label="下一页：{nxt[2]}">›</a>' if nxt else ''
    fab = (
        '<nav class="fab" id="fab" aria-label="快捷导航">'
        '<div class="fabm" id="fabm">'
        '<button type="button" class="fb" data-a="top" data-tip="回到顶部" aria-label="回到顶部">↑</button>'
        + fab_prv + fab_nxt +
        '<a class="fb" href="index.html" data-tip="首页 · 摩西五经" aria-label="首页">⌂</a>'
        '<button type="button" class="fb" data-a="topbar" data-tip="显示/隐藏顶栏" aria-label="显示或隐藏顶栏">⇕</button>'
        '<button type="button" class="fb" data-a="bot" data-tip="跳到页底" aria-label="跳到页底">↓</button>'
        '</div>'
        '<button type="button" class="fabt" aria-expanded="false" aria-controls="fabm" aria-label="快捷导航" title="快捷导航">✦</button>'
        '</nav>'
    )

    page_title = '摩西五经 · 欧陆改革宗研读 · GROKstudy' if fn == 'index.html' else f'{_h.escape(title)} · 摩西五经 GROKstudy'
    return f'''<!doctype html><html lang="zh-CN" data-theme="dark"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{page_title}</title><meta name="description" content="{_h.escape(desc)}">
<meta name="theme-color" content="#0d1430"><link rel="icon" href="data:image/svg+xml,<svg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 100 100%22><text y=%22.9em%22 font-size=%2290%22>📜</text></svg>">
<link rel="stylesheet" href="assets/site.css?v={VERSION}"><link rel="stylesheet" href="assets/mmap.css?v={VERSION}"><meta name="view-transition" content="same-origin">
<script>try{{var t=localStorage.getItem('p5-theme');if(t)document.documentElement.dataset.theme=t;var w=localStorage.getItem('p5-tocw');if(w){{var n=+w;if(n>=220&&n<=640)document.documentElement.style.setProperty('--toc',n+'px')}}if(localStorage.getItem('p5-top')==='off')document.documentElement.classList.add('top-off')}}catch(e){{}}</script></head>
<body><a class="skip-link" href="#main">跳到正文</a><div class="clouds" aria-hidden="true"><i></i><i></i><i></i></div>
<header class="top" id="topbar">
<button type="button" class="tb" data-a="toc" aria-label="显示/隐藏目录" title="目录（快捷键 T）">☰</button>
<a class="brand" href="index.html">📜 <b>摩西五经</b><span class="bt">· 欧陆改革宗</span><small>v7</small></a>
<nav class="nav" aria-label="全站导航">{nav_html}</nav>
<div class="ttools">
<button type="button" class="tb" data-a="search" title="全站搜索（快捷键 /）" aria-label="全站搜索">🔍</button>
<button type="button" class="tb" data-a="focus" title="只看重点/难点/基督卡片" aria-label="只看重点">🎯</button>
<button type="button" class="tb" data-a="fs" data-v="-1" title="缩小字号" aria-label="缩小字号">A-</button>
<button type="button" class="tb" data-a="fs" data-v="1" title="放大字号" aria-label="放大字号">A+</button>
<div class="tpw"><button type="button" class="tb" id="themeBtn" aria-haspopup="true" aria-expanded="false" title="切换配色主题" aria-label="切换配色主题">🎨</button><div class="tpop" id="tpop" role="menu">{theme_btns}</div></div>
<button type="button" class="tb" data-a="topbar" title="隐藏顶栏，扩大阅读空间" aria-label="隐藏顶栏">▴</button>
</div></header>
<button type="button" class="top-restore" id="topRestore" data-a="topbar" aria-label="显示顶栏" title="显示顶栏">▾ 顶栏</button>
<div class="prog"></div>
<aside class="toc" id="toc" aria-label="本页目录">
<div class="toc-hd"><h4>📑 本页目录</h4><button type="button" class="tb" data-a="toc" style="width:30px;height:30px;font-size:14px" aria-label="隐藏目录" title="隐藏目录">✕</button></div>
<div class="toclv" role="group" aria-label="目录展开层级"><span>展开到</span><button type="button" data-lv="1" aria-pressed="false">1级</button><button type="button" data-lv="2" aria-pressed="false">2级</button><button type="button" data-lv="3" aria-pressed="false">3级</button><button type="button" data-lv="9" id="tocAll" aria-pressed="false">全部</button></div>
<input id="tocq" type="search" placeholder="🔍 筛选本页目录…" aria-label="筛选本页目录">
<nav class="tocnav"><ol id="tocl"></ol></nav>
<details class="toc-site"><summary>🗂️ 全站 12 页速跳</summary><div class="toc-site-list">{site_switcher}</div></details>
<div class="toc-resizer" role="separator" aria-orientation="vertical" aria-label="拖动以调整目录宽度" tabindex="0"></div></aside>
<div class="scrim"></div>
<main id="main" tabindex="-1"{(f' data-bk="{bk}"' if bk else '')}>{crumb}<div class="hero">{hero}</div>{body}{pager}
<footer>📜 摩西五经 · 欧陆改革宗深度研读 · <span class="ver">{SLUG}</span> · {VERSION}（{DATE}，北京时间 UTC+8） · <a href="sources.html">导读与来源</a> · 快捷键 T 目录 / 搜索</footer></main>
{fab}
<div id="svg-lb" class="svg-lb" role="dialog" aria-modal="true" aria-label="示意图放大查看" hidden>
  <div class="svg-lb-bar"><b id="svg-lb-title">示意图</b>
    <div class="svg-lb-ctrl">
      <button type="button" data-lb="out" aria-label="缩小">－</button>
      <span id="svg-lb-pct">100%</span>
      <button type="button" data-lb="in" aria-label="放大">＋</button>
      <button type="button" data-lb="reset" aria-label="重置">重置</button>
      <button type="button" data-lb="close" aria-label="关闭">✕</button>
    </div>
  </div>
  <div class="svg-lb-stage" id="svg-lb-stage"><div class="svg-lb-inner" id="svg-lb-inner"></div></div>
  <div class="svg-lb-hint">拖动平移 · 滚轮或双指缩放 · Esc 关闭</div>
</div>
<div id="srch-modal" class="srch-modal" role="dialog" aria-modal="true" aria-label="全站搜索" hidden>
  <div class="srch-box">
    <div class="srch-hd"><input id="srch-in" type="search" placeholder="🔍 搜索全站章节、专题、术语、经文…（例：他玛、西奈、toledot、创15）" aria-label="搜索关键词" autocomplete="off"><button type="button" data-srch-close aria-label="关闭搜索">✕</button></div>
    <div class="srch-meta" id="srch-meta">输入关键词即时检索全站 12 页</div>
    <div class="srch-res" id="srch-res" role="listbox"></div>
  </div>
</div>
<script src="assets/site.js?v={VERSION}" defer></script><script src="assets/verse.js?v={VERSION}" defer></script><script src="assets/mmap.js?v={VERSION}" defer></script></body></html>'''

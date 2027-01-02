# -*- coding: utf-8 -*-
import html as _h

VERSION = 'v11.0.0'
DATE = '2027-01-02'
TAG = 'v11.0.0-20270102'
SLUG = 'pentateuch-20270102-v11-grokstudy'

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

# 顶栏与侧边栏同源配置：6 组两字精炼导航，每组含多条实用直达项
NAV_GROUPS = [
    ('①', '📜', '五经', [
        ('1.1', 'index.html', '📜', '摩西五经', '全景 · 故事线 · 基督预表'),
        ('1.2', 'genesis.html', '🌅', '创世记', '创造 · 堕落 · 应许 · 50章'),
        ('1.3', 'exodus.html', '🔥', '出埃及记', '救赎 · 西奈立约 · 会幕 · 40章'),
        ('1.4', 'leviticus.html', '🐑', '利未记', '五祭 · 赎罪日 · 节期 · 27章'),
        ('1.5', 'numbers.html', '🏕️', '民数记', '旷野 · 试炼 · 保守 · 36章'),
        ('1.6', 'deuteronomy.html', '⚖️', '申命记', '圣约更新 · 示玛 · 34章'),
    ]),
    ('②', '🤝', '圣约', [
        ('2.1', 'covenant.html', '🤝', '圣约神学总览', '救赎 · 工作 · 恩典三约'),
        ('2.2', 'covenant.html#law', '⚖️', '律法三重区分与功用', '道德/礼仪/民事与第三功用'),
        ('2.3', 'covenant.html#divine-names', '✨', '神的名字与渐进启示', '耶和华 · 全能的神 · 立约启示'),
        ('2.4', 'index.html#typology', '✝️', '五经中的基督预表', '12 大预表直达对应卷章'),
    ]),
    ('③', '✝️', '相信', [
        ('3.1', 'creeds.html', '✝️', '三大信经', '使徒 · 尼西亚 · 亚他那修原文'),
        ('3.2', 'confessions.html', '📚', '信条与五经', '三项联合信条 × 五经主题总览'),
        ('3.3', 'confessions.html#decal', '🔟', '十诫与海德堡感恩', '两块法版与主日 34–44 对照'),
    ]),
    ('④', '🗺️', '背景', [
        ('4.1', 'atlas.html', '🗺️', '地理舞台与多源地图', '情景图 · 底图 · 9 源实时图'),
        ('4.2', 'atlas.html#master', '⏳', '五经总时间线', '从创造列祖到摩押平原'),
        ('4.3', 'genesis.html#ane', '🌍', '古代近东文化对照', '相似背景与神学根本分野'),
        ('4.4', 'genesis.html#genealogy', '🌳', '人物谱系与应许后裔', '创5/10/11/36 与十二支派图'),
    ]),
    ('⑤', '🧠', '记忆', [
        ('5.1', 'memory.html', '🧠', '记忆中心与五指法', '五指速记 · 数字记忆法'),
        ('5.2', 'memory.html#cards', '🃏', '综合翻转记忆卡', '核心神学与五经要点自测'),
        ('5.3', 'memory.html#quiz', '✅', '综合测验', '即时批改与错题解析'),
    ]),
    ('⑥', '🔗', '资料', [
        ('6.1', 'sources.html', '🔗', '导读与来源', '阅读路线 · 参考资源 · 版本'),
        ('6.2', 'sources.html#glossary', '📖', '希伯来关键词术语表', '24 个核心希伯来与改革宗术语'),
        ('6.3', 'sources.html#verify', '✅', '信条原文核对报告', '166 处 CCI 原文逐条核对记录'),
    ]),
]

# 16 套精致高对比主题（8 套纸感浅色 + 8 套夜读深色，默认「羊皮纸」，每个按钮自带该主题配色底纹）
THEMES = [
    # 8 套浅色纸感系
    ('parchment', '📜', '羊皮纸', '默认 · 古卷温润', '#f5ecd8', '#9a5a14', '#2b2015'),
    ('light',     '🌅', '晨曦米白', '明亮柔和', '#f6f3ec', '#855200', '#181d30'),
    ('ivory',     '📃', '象牙宣纸', '温雅书房', '#fbf8f1', '#7c5329', '#251e16'),
    ('forest',    '🌲', '翡翠森林', '清润护眼', '#e9f5ee', '#047650', '#0d2a21'),
    ('sumi',      '🖋️', '水墨朱砂', '古籍宣纸', '#f3f1eb', '#b91c1c', '#1c1b19'),
    ('celadon',   '🏺', '青瓷天青', '宋瓷青釉', '#edf4f5', '#196d7c', '#162e36'),
    ('blossom',   '🌸', '素笺淡霞', '雅致绛梅', '#faf1f3', '#a63a5a', '#331c24'),
    ('linen',     '🧶', '亚麻暖灰', '沉静亚麻', '#f0eee9', '#6e5233', '#23201b'),
    # 8 套深色夜读系
    ('dark',      '🌌', '星空深蓝', '经典夜读', '#0d1430', '#f5c451', '#e8ecf8'),
    ('grape',     '🍇', '葡萄紫金', '皇室深紫', '#1a1030', '#d8b4fe', '#f3edfc'),
    ('ocean',     '🌊', '海洋蔚蓝', '深海青碧', '#0d2538', '#2dd4bf', '#e4f3fc'),
    ('pine',      '🌲', '松烟墨夜', '冷杉墨绿', '#0b1915', '#52b788', '#e4f2eb'),
    ('walnut',    '🪵', '胡桃书房', '复古深棕', '#1a130e', '#d49b54', '#f5eadc'),
    ('slate',     '🪨', '暮色石板', '冷峻青灰', '#121822', '#7dd3fc', '#e6edf7'),
    ('obsidian',  '🖤', '曜石鎏金', '黑金典藏', '#0e0d0b', '#e6b85c', '#f3ece0'),
    ('hc',        '🔆', '高对比护眼', '最大对比度', '#090908', '#ffd400', '#fffaf0'),
]

# 12 套差异化标记系统 + 纯净无标
MARK_STYLES = [
    ('pastel',    '🌸', '清雅水彩', '柔和水彩底纹 + 清爽彩字'),
    ('ink',       '🖋️', '彩色钢笔', '宝石彩字 + 精细底线'),
    ('pill',      '💊', '结构胶囊', '结构逻辑胶囊 + 核心暖底'),
    ('editorial', '📰', '双色底纹', '书刊双色色带 + 左侧色条'),
    ('pen',       '✏️', '手账划线', '实线/虚线/波浪线笔触'),
    ('typo',      '🔠', '层级缩放', '核心微放大加粗 + 连接词微标'),
    ('flash',     '⚡', '闪记层次', '高对比强色块 · 速记速背'),
    ('rubric',    '📜', '古典朱批', '改教古卷朱红/靛青批注'),
    ('pulpit',    '🏛️', '讲台大纲', '左竖标强调 + 讲章脉络'),
    ('card',      '🏷️', '彩虹标签', '圆角微框标签 + 清透底色'),
    ('line',      '📏', '线条秩序', '纯实线/虚线/双线底纹无底色'),
    ('glow',      '✨', '柔雾微光', '半底荧光扫过 + 轻柔着色'),
    ('off',       '🧽', '纯净无标', '关闭全部标记 · 纯净阅读'),
]

# 12 套独立标记配色（与 12 套标记系统自由组合 = 144 种）
MARK_PALETTES = [
    ('reformed', '📜', '经典书卷', '#a6620a', '#1d5fa7', '#0e7490', '#6d3fc0'),
    ('forest',   '🌿', '清新森系', '#1b7a46', '#0f766e', '#3f6212', '#0369a1'),
    ('warm',     '☀️', '暖阳琥珀', '#b45309', '#c2410c', '#a16207', '#be185d'),
    ('jewel',    '💎', '宝石典雅', '#7e22ce', '#1d4ed8', '#0f766e', '#b91c1c'),
    ('morandi',  '🎨', '莫兰迪雅色', '#8b6f4e', '#58748a', '#5b7d72', '#7e6a89'),
    ('celadon',  '🏺', '宋瓷青釉', '#1c727f', '#2e6a9e', '#3a7d5c', '#8c5a3c'),
    ('ocean',    '🌊', '深海蔚蓝', '#0369a1', '#0d9488', '#4338ca', '#0284c7'),
    ('blossom',  '🌸', '晚霞樱红', '#be185d', '#9333ea', '#c2410c', '#0f766e'),
    ('autumn',   '🍁', '秋叶枫金', '#b91c1c', '#b45309', '#4d7c0f', '#92400e'),
    ('royal',    '👑', '皇室紫金', '#6d28d9', '#a16207', '#1e40af', '#9d174d'),
    ('inkmono',  '🖋️', '极简雅墨', '#334155', '#475569', '#52525b', '#1e293b'),
    ('vivid',    '⚡', '鲜明速背', '#d97706', '#2563eb', '#059669', '#dc2626'),
]

# 6 个简体中文圣经经文来源（自动回退本地 RCUV 2010 零失败兜底）
BIBLE_SOURCES = [
    ('rcuv-local',  '⚡', '和合本修订版 2010 · 本地离线', '默认 · 49卷463章极速零失败'),
    ('fhl-rcuv',    '🌐', '和合本修订版 2010 · 信望爱在线', '在线直连 · 失败自动回退本地'),
    ('fhl-cuv',     '📜', '和合本 CUV · 信望爱在线', '经典和合本 · 自动回退'),
    ('bolls-cunps', '🌍', '新标点和合本 CUNP · Bolls 全球', '全球加速 · 自动回退本地'),
    ('fhl-ncv',     '📖', '圣经新译本 NCV · 信望爱在线', '现代直译对照 · 自动回退'),
    ('fhl-csb',     '📘', '中文标准译本 CSB · 信望爱在线', '准确流畅译本 · 自动回退'),
]

def _base_file(href):
    return href.split('#', 1)[0]

def _find_meta(fn):
    for gn, gi, gt, items in NAV_GROUPS:
        for pn, f, pi, pt, ps in items:
            if _base_file(f) == fn and '#' not in f:
                return gn, gi, gt, pn, pi, pt
    return '①', '📜', '五经', '1.1', '📜', '摩西五经'

def page(fn, title, desc, hero, body, bk=None):
    gn, gi, gt, pn, pi, pt = _find_meta(fn)
    nav_parts = []
    site_links = []
    for gidx, (gnum, gico, gtitle, items) in enumerate(NAV_GROUPS):
        is_g_on = any(_base_file(f) == fn and '#' not in f for _, f, _, _, _ in items)
        links = ''.join(
            f'<a href="{f}" class="{"on" if (f == fn) else ""}">'
            f'<span class="pn">{pnum}</span><span class="pi">{pico}</span>'
            f'<span class="pt"><b>{ptitle}</b><small>{psub}</small></span></a>'
            for pnum, f, pico, ptitle, psub in items
        )
        dd_id = f'ndd-{gidx}'
        nav_parts.append(
            f'<div class="ng{" on" if is_g_on else ""}" data-dd="{dd_id}">'
            f'<button type="button" class="ngb" aria-haspopup="true" aria-expanded="false" aria-controls="{dd_id}">'
            f'<span class="gn">{gnum}</span><span class="gi">{gico}</span><span>{gtitle}</span><i>▾</i></button>'
            f'<div class="ndd" id="{dd_id}" role="menu"><b class="ndh">{gnum} {gico} {gtitle}</b>{links}</div></div>'
        )
        site_links.append(f'<div class="tsg">{gnum} {gico} {gtitle}</div>')
        for pnum, f, pico, ptitle, _ in items:
            if '#' in f:
                continue
            site_links.append(
                f'<a href="{f}" class="{"on" if f == fn else ""}"><span>{pnum}</span> {pico} {ptitle}</a>'
            )
    nav_html = ''.join(nav_parts)
    site_switcher = ''.join(site_links)

    bsrc_btns = ''.join(
        f'<button type="button" class="bs-btn" data-bsrc="{bid}" aria-label="圣经来源：{bname}">'
        f'<span class="bsi">{bico}</span><span class="bst"><b>{bname}</b><small>{bdesc}</small></span></button>'
        for bid, bico, bname, bdesc in BIBLE_SOURCES
    )
    theme_btns = ''.join(
        f'<button type="button" class="th-btn" data-theme="{tid}" style="--sw:{bg};--sa:{ac};--si:{fg}" aria-label="{name}">'
        f'<span class="tpv" aria-hidden="true"><i></i><em></em></span>'
        f'<b>{ico} {name}</b><small>{sub}</small></button>'
        for tid, ico, name, sub, bg, ac, fg in THEMES
    )
    mark_btns = ''.join(
        f'<button type="button" class="mk-btn" data-mks="{mid}" aria-label="标记系统：{mname}">'
        f'<span class="mki">{mico}</span><span class="mkt"><b>{mname}</b><small>{mdesc}</small></span></button>'
        for mid, mico, mname, mdesc in MARK_STYLES
    )
    mpal_btns = ''.join(
        f'<button type="button" class="mp-btn" data-mpal="{pid}" aria-label="标记配色：{pname}">'
        f'<span class="mp-dots" aria-hidden="true">'
        f'<i style="background:{c1}"></i><i style="background:{c2}"></i><i style="background:{c3}"></i><i style="background:{c4}"></i>'
        f'</span><b>{pico} {pname}</b></button>'
        for pid, pico, pname, c1, c2, c3, c4 in MARK_PALETTES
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
        '<button type="button" class="fb" data-a="bot" data-tip="跳到页底" aria-label="跳到页底">↓</button>'
        '</div>'
        '<button type="button" class="fabt" aria-expanded="false" aria-controls="fabm" aria-label="快捷导航" title="快捷导航">✦</button>'
        '</nav>'
    )

    th_rx = '|'.join(t[0] for t in THEMES)
    mk_rx = '|'.join(m[0] for m in MARK_STYLES)
    mp_rx = '|'.join(p[0] for p in MARK_PALETTES)

    page_title = '摩西五经 · 欧陆改革宗研读 · GROKstudy' if fn == 'index.html' else f'{_h.escape(title)} · 摩西五经 GROKstudy'
    return f'''<!doctype html><html lang="zh-CN" data-theme="parchment" data-mks="pastel" data-mpal="reformed"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{page_title}</title><meta name="description" content="{_h.escape(desc)}">
<meta name="theme-color" content="#f5ecd8"><link rel="icon" href="data:image/svg+xml,<svg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 100 100%22><text y=%22.9em%22 font-size=%2290%22>📜</text></svg>">
<link rel="stylesheet" href="assets/site.css?v={VERSION}"><link rel="stylesheet" href="assets/mmap.css?v={VERSION}"><meta name="view-transition" content="same-origin">
<script>try{{var d=document.documentElement,L=localStorage;var t=L.getItem('pt_theme');if(/^({th_rx})$/.test(t||''))d.dataset.theme=t;else d.dataset.theme='parchment';var m=L.getItem('p5-mks');if(/^({mk_rx})$/.test(m||''))d.dataset.mks=m;var mp=L.getItem('p5-mpal');if(/^({mp_rx})$/.test(mp||''))d.dataset.mpal=mp;var fsc=L.getItem('p5-fscale');if(/^(92|100|110|120)$/.test(fsc||''))d.style.setProperty('--fs',(17*(+fsc)/100).toFixed(2)+'px');var lh=L.getItem('p5-lh');if(/^(1\\.65|1\\.85|2\\.08)$/.test(lh||''))d.style.setProperty('--lh',lh);var wm=L.getItem('p5-warm');if(/^(0|1|2)$/.test(wm||''))d.dataset.warm=wm;if(L.getItem('p5-focus')==='1')d.dataset.focus='on';if(L.getItem('p5-measure')==='focus')d.dataset.measure='focus';var w=L.getItem('p5-tocw');if(w){{var n=+w;if(n>=220&&n<=640)d.style.setProperty('--toc',n+'px')}}}}catch(e){{}}</script></head><body>
<a class="skip-link" href="#main">跳到正文</a>
<div class="clouds" aria-hidden="true"><i></i><i></i><i></i></div>
<div class="warm-veil" aria-hidden="true"></div>
<header class="top"><button type="button" class="tb" data-a="toc" title="显示/隐藏左侧目录（快捷键 T）" aria-label="显示或隐藏目录">☰</button>
<nav class="nav" aria-label="全站导航">{nav_html}</nav>
<div class="ttools">
<div class="tpw"><button type="button" class="tb" id="themeBtn" aria-haspopup="true" aria-expanded="false" aria-controls="tpop" title="控制中心：搜索 · 顶栏 · 阅读辅助 · 6圣经源 · 16主题 · 12×12标记" aria-label="主题与阅读设置中心">🎨</button><div class="tpop" id="tpop" role="menu">
  <div class="tp-top"><b>🎨 阅读与外观设置中心</b><button type="button" class="tp-x" data-tpop-close aria-label="关闭设置面板">✕</button></div>
  <div class="tp-pin"><div class="tp-act">
    <button type="button" class="tp-qbtn" data-a="search"><span class="qi">🔍</span><span class="qt"><b>全站搜索</b><small>快捷键 /</small></span></button>
    <button type="button" class="tp-qbtn on" id="autoHideBtn" role="switch" aria-checked="true"><span class="qi">🧭</span><span class="qt"><b>顶部导航</b><small id="autoHideState">自动隐藏</small></span></button>
  </div>
  <div class="tp-tabs" role="tablist" aria-label="设置分类">
    <button type="button" class="tp-tab on" role="tab" aria-selected="true" data-tptab="theme">🎨 主题</button>
    <button type="button" class="tp-tab" role="tab" aria-selected="false" data-tptab="mark">🖍️ 标记</button>
    <button type="button" class="tp-tab" role="tab" aria-selected="false" data-tptab="bible">📖 圣经</button>
    <button type="button" class="tp-tab" role="tab" aria-selected="false" data-tptab="aids">👁️ 辅助</button>
  </div></div>
  <div class="tp-body">
    <div class="tp-pane on" data-tppane="theme" role="tabpanel">
      <div class="tp-sec"><div class="tp-hd">🎨 配色主题（16 套 · 默认羊皮纸）</div><div class="th-list">{theme_btns}</div></div>
    </div>
    <div class="tp-pane" data-tppane="mark" role="tabpanel">
      <div class="tp-sec"><div class="tp-hd">🖍️ 标记系统（12 套 + 纯净 · 快捷键 M）</div><div class="mk-grid">{mark_btns}</div></div>
      <div class="tp-sec"><div class="tp-hd">🌈 标记配色（12 套独立配色 · 144 种组合）</div><div class="mp-grid">{mpal_btns}</div></div>
    </div>
    <div class="tp-pane" data-tppane="bible" role="tabpanel">
      <div class="tp-sec"><div class="tp-hd">📖 圣经经文来源（6 源 · 自动回退本地兜底）</div><div class="bs-list">{bsrc_btns}</div></div>
    </div>
    <div class="tp-pane" data-tppane="aids" role="tabpanel">
      <div class="tp-sec"><div class="tp-hd">👁️ 阅读辅助</div><div class="ra-box">
        <div class="ra-row"><span>字号</span><div class="ra-seg" role="group" aria-label="字号选择">
          <button type="button" data-fscale="92">小</button><button type="button" data-fscale="100" class="on">标准</button><button type="button" data-fscale="110">舒适</button><button type="button" data-fscale="120">大</button>
        </div></div>
        <div class="ra-row"><span>行距</span><div class="ra-seg" role="group" aria-label="行距选择">
          <button type="button" data-lh="1.65">紧凑</button><button type="button" data-lh="1.85" class="on">舒适</button><button type="button" data-lh="2.08">宽松</button>
        </div></div>
        <div class="ra-row"><span>阅读版宽</span><div class="ra-seg" role="group" aria-label="阅读版宽">
          <button type="button" data-measure="wide" class="on">100% 全宽</button><button type="button" data-measure="focus">适中聚拢</button>
        </div></div>
        <div class="ra-row"><span>护眼暖光</span><div class="ra-seg" role="group" aria-label="护眼暖光">
          <button type="button" data-warm="0" class="on">关闭</button><button type="button" data-warm="1">轻暖</button><button type="button" data-warm="2">深度</button>
        </div></div>
        <div class="ra-row"><span>专注聚焦</span><div class="ra-seg" role="group" aria-label="专注聚焦模式">
          <button type="button" data-focus="0" class="on">关闭</button><button type="button" data-focus="1">开启</button>
        </div></div>
        <div class="ra-foot"><button type="button" class="ra-rst" id="resetAllBtn">↺ 恢复默认设置（羊皮纸）</button></div>
      </div></div>
    </div>
  </div>
</div></div>
</div></header>
<div class="prog"></div>
<aside class="toc" id="toc" aria-label="本页目录">
<div class="toc-hd"><h4>📑 本页目录</h4><button type="button" class="tb" data-a="toc" style="width:30px;height:30px;font-size:14px" aria-label="隐藏目录" title="隐藏目录">✕</button></div>
<div class="toclv" role="group" aria-label="目录展开层级"><span>展开到</span><button type="button" data-lv="1" aria-pressed="false">1级</button><button type="button" data-lv="2" aria-pressed="false">2级</button><button type="button" data-lv="3" aria-pressed="false">3级</button><button type="button" data-lv="9" id="tocAll" aria-pressed="false">全部</button></div>
<div class="toc-q"><input id="tocq" type="search" placeholder="筛选本页标题…" aria-label="筛选本页目录"></div>
<nav class="tocnav"><ol id="tocl"></ol></nav>
<details class="toc-site"><summary>🗂️ 全站 12 页速跳</summary><div class="toc-site-list">{site_switcher}</div></details>
<div class="toc-resizer" role="separator" aria-orientation="vertical" aria-label="拖动调整目录宽度" tabindex="0" title="拖动调整目录宽度"></div>
</aside>
<div class="scrim"></div>
<main id="main" tabindex="-1"{(f' data-bk="{bk}"' if bk else '')}>{crumb}<header class="phead">{hero}</header>{body}{pager}
<footer class="foot"><b>📜 摩西五经 GROKstudy</b> · <span class="foot-vb">{VERSION} · {DATE}</span> · <span class="ver">{SLUG}</span> · <a href="sources.html">导读与来源</a> · 快捷键 <code>T</code> 目录 · <code>/</code> 搜索 · <code>M</code> 切换标记</footer></main>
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
<div class="toast" id="toast" role="status" aria-live="polite"></div>
<script src="assets/site.js?v={VERSION}" defer></script><script src="assets/verse.js?v={VERSION}" defer></script><script src="assets/mmap.js?v={VERSION}" defer></script></body></html>'''

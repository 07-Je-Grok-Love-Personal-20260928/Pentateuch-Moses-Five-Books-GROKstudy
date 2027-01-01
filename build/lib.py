# -*- coding: utf-8 -*-
import json,re,html as _h,os
from bible import verses
CCI='/workspace/cci'
_h_=json.load(open(f'{CCI}/heidelberg.json'));_b=json.load(open(f'{CCI}/belgic.json'));_d=json.load(open(f'{CCI}/dort.json'));CR=json.load(open(f'{CCI}/creeds.json'))
HCQ={q['q']:dict(q,ld=l['number'],url=l.get('url')) for l in _h_['lordsdays'] for q in l['questions']}
BCA={a['number']:a for a in _b['articles']}
DH={'1':_d['heads'][0],'2':_d['heads'][1],'3-4':_d['heads'][2],'5':_d['heads'][3]}
USED=[]  # (kind, id, url, plain text) 供在线核对
def esc(s): return _h.escape(s,quote=False)
def sup(t): return re.sub(r'\^(\d+)',r'<sup>\1</sup>',esc(t))
def plain(t): return re.sub(r'\^\d+','',t)
def V(ref,show=None):
    """和合本经文（getbible.net 'cus' 简体和合本，构建时取得）"""
    parts=[r.strip() for r in ref.split(';')]
    t=''.join(verses(p) for p in parts)
    return f'<blockquote class="vs">{esc(t)}<cite>— {esc(show or ref)}</cite></blockquote>'
def VI(ref): return f'「{esc(verses(ref))}」<span class="cs sm">（{esc(ref)}）</span>'
def HC(n,note=''):
    q=HCQ[n];USED.append(('HC',n,q['url'],plain(q['question'])+plain(q['answer'])))
    rf='；'.join(f'{i+1}. {r}' for i,r in enumerate(q['refs']))
    return (f'<div class="cq"><div class="h"><span class="tag">海德堡要理问答</span>第 {q["ld"]} 主日 · 第 {n} 问{(" · "+note) if note else ""}</div>'
            f'<div class="q">{sup(q["question"])}</div><div class="a">{sup(q["answer"]).replace(chr(10)+chr(10),"<br>")}</div>'
            +(f'<div class="rf">经文出处：{esc(rf)}</div>' if rf else '')+f'<div class="src">原文出处：<a href="{q["url"]}" target="_blank" rel="noopener">{q["url"]}</a></div></div>')
def BC(n,note='',paras=None):
    a=BCA[n];txt=a['text'];ps=txt.split('\n\n')
    if paras: ps=[ps[i] for i in paras]
    for p in ps: USED.append(('BC',n,a['url'],plain(p)))
    rf='；'.join(f'{i+1}. {r}' for i,r in enumerate(a['refs']))
    part=''
    return (f'<div class="cq"><div class="h"><span class="tag">比利时信条</span>{esc(a["title"])}{part}{(" · "+note) if note else ""}</div>'
            +''.join(f'<p class="a">{sup(p)}</p>' for p in ps)+(f'<div class="rf">经文出处：{esc(rf)}</div>' if rf and not paras else '')
            +f'<div class="src">原文出处：<a href="{a["url"]}" target="_blank" rel="noopener">{a["url"]}</a></div></div>')
def DT(h,n,note=''):
    hd=DH[h];a=[x for x in hd['articles'] if x['number']==int(n)][0]
    body=[l for l in a['text'].split('\n') if l.strip() and not l.startswith('- ')]
    for p in body: USED.append(('DT',f'{h}/{n}',a['url'],plain(p)))
    rf='；'.join(f'{i+1}. {r}' for i,r in enumerate(a['refs']))
    return (f'<div class="cq"><div class="h"><span class="tag">多特信经</span>{esc(hd["title"])} · {esc(a["title"])}{(" · "+note) if note else ""}</div>'
            +''.join(f'<p class="a">{sup(p)}</p>' for p in body)+(f'<div class="rf">经文出处：{esc(rf)}</div>' if rf else '')
            +f'<div class="src">原文出处：<a href="{a["url"]}" target="_blank" rel="noopener">{a["url"]}</a></div></div>')
def CQ(tag,title,text,url):
    """其他 ccifellowship.org 逐字摘引（如仪文）"""
    USED.append(('CCI',title,url,text))
    return f'<div class="cq"><div class="h"><span class="tag">{esc(tag)}</span>{esc(title)}</div><p class="a">{esc(text)}</p><div class="src">原文出处：<a href="{url}" target="_blank" rel="noopener">{url}</a></div></div>'
# ---------- 大纲编号 / 多级标题 ----------
CN=['','一','二','三','四','五','六','七','八','九','十','十一','十二','十三','十四','十五','十六']
_page_i=0; _part_i=0; _sec_i=0
def reset_outline(page_idx=0):
    global _page_i,_part_i,_sec_i; _page_i=page_idx; _part_i=0; _sec_i=0
def _cn(n):
    return CN[n] if n<len(CN) else str(n)
def part(id,icon,title,c1='#7c3aed',c2='#0ea5e9'):
    """页内一级板块：编号与目录二级（如 2.1、2.2）完全一致。"""
    global _part_i,_sec_i
    _part_i+=1; _sec_i=0
    no=_cn(_part_i)+'、'
    return (f'<section class="part" id="{id}">'
            f'<h2 data-t="{esc(title)}" data-no="{no}" data-ic="{esc(icon)}"><span class="ic" style="--c1:{c1};--c2:{c2}">{icon}</span>'
            f'<span class="nu">{no}</span><span>{title}</span></h2>')
def endpart():
    return '</section>'
def sec(id,icon,title,body,c1='#7c3aed',c2='#0ea5e9',no=''):
    """页内二级小节：编号与目录三级（如 2.1.1）一致。"""
    global _sec_i
    _sec_i+=1
    num=f'{_part_i}.{_sec_i}' if _part_i else (no or str(_sec_i))
    return (f'<section class="sec" id="{id}"><h3 data-t="{esc(title)}" data-no="{num}" data-ic="{esc(icon)}">'
            f'<span class="ic" style="--c1:{c1};--c2:{c2}">{icon}</span>'
            f'<span class="nu">{num}</span><span>{title}</span></h3>{body}</section>')
def h3(id,t):
    """三级小节（渲染为 h4，供目录 1.1.1 收集）。"""
    return f'<h4 id="{id}" data-t="{esc(t)}">{t}</h4>'
KIND={'key':('⭐','重点'),'hard':('🧩','难点'),'christ':('✝️','指向基督'),'cov':('🤝','圣约神学'),'app':('🌱','应用'),'bg':('🏺','真实背景'),'ane':('🌍','古代近东文化'),'mem':('🧠','记忆'),'conf':('📜','信条')}
def card(kind,title,body):
    ic,lab=KIND[kind]
    return f'<div class="card {kind}"><div class="ct0"><i>{ic}</i>{lab} · {title}</div>{body}</div>'
def grid(*cs,cls=''): return f'<div class="grid {cls}">{"".join(cs)}</div>'
def table(head,rows,stack=True):
    th=''.join(f'<th>{h}</th>' for h in head)
    tr=''.join('<tr>'+''.join(f'<td data-l="{esc(re.sub("<[^>]+>","",head[i]))}">{c}</td>' for i,c in enumerate(r))+'</tr>' for r in rows)
    return f'<div class="tw"><table class="{"st" if stack else ""}"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'
def tl(items,two=True):
    o=[]
    for it in items:
        y,t,desc,ref,c=(list(it)+[None]*5)[:5]
        o.append(f'<div class="it" style="--c:{c or "var(--gold)"}"><div class="yr">{y}</div><div class="tt">{t}</div><div>{desc}</div>{f"<div class=ref>📖 {ref}</div>" if ref else ""}</div>')
    return f'<div class="tl{" two" if two else ""}">{"".join(o)}</div>'
COL=['#f5c451','#fb923c','#ff6b8b','#a78bfa','#60a5fa','#2dd4bf','#4ade80','#f472b6']
def flow(steps):
    o=[]
    for i,s in enumerate(steps):
        t,desc,ref=(list(s)+[None]*3)[:3]
        o.append(f'<div class="st" style="--c:{COL[i%len(COL)]}"><b>{t}</b><span>{desc}</span>{f"<em>{ref}</em>" if ref else ""}</div>')
    return f'<div class="flow">{"".join(o)}</div>'
def mind(core,branches):
    o=[]
    for i,(t,leaves) in enumerate(branches):
        o.append(f'<div class="mb" style="--c:{COL[i%len(COL)]}"><div class="mstem" aria-hidden="true"></div><h5>{t}</h5><div class="lf">{"".join(f"<span>{l}</span>" for l in leaves)}</div></div>')
    return f'<div class="mind"><div class="core">{core}</div><div class="mroot" aria-hidden="true"></div><div class="br">{"".join(o)}</div></div>'
def flash(cards):
    return '<div class="flash">'+''.join(f'<div class="fc" role="button" aria-label="记忆卡：{esc(re.sub("<[^>]+>","",a))}"><div class="in"><div class="fa">{a}<small>点按翻面</small></div><div class="fb">{b}</div></div></div>' for a,b in cards)+'</div>'
def quiz(items):
    o=['<div class="quiz"><div class="score"></div>']
    for q,ops,ans,ex in items:
        bt=''.join(f'<button type="button" data-k="{1 if i==ans else 0}">{"ABCD"[i]}. {op}</button>' for i,op in enumerate(ops))
        o.append(f'<div class="qz"><p>❓ {q}</p><div class="op">{bt}</div><div class="ex">💡 {ex}</div></div>')
    o.append('<button type="button" class="btn" data-a="reset">🔄 重新作答</button></div>')
    return ''.join(o)
def mn(t,s=''): return f'<div class="mn">{t}{f"<small>{s}</small>" if s else ""}</div>'
def fold(t,body,open_=False): return f'<details class="fold"{" open" if open_ else ""}><summary>{t}</summary><div>{body}</div></details>'
def chips(*cs): return '<div class="legend">'+''.join(f'<span class="chip {c}">{t}</span>' for t,c in cs)+'</div>'
LEGEND=chips(('⭐ 重点','g'),('🧩 难点','r'),('✝️ 指向基督','v'),('🤝 圣约','t'),('🏺 真实背景','s'),('🌍 近东文化','o'),('🌱 应用','n'),('📜 信条原文（CCI 逐字）',''))
def hero(kick,title,lead,fl=('📜','🔥','🐑'),extra=''):
    return f'<div class="ph-top"><h1>{title}</h1><span class="ph-kick">{kick}</span></div><p class="lead">{lead}</p>{extra}'
def tldr(items):
    """参考网站式本页三要点条：items=[(color_css, title, desc), ...]"""
    return '<div class="tldr" role="list" aria-label="本页要点">'+''.join(
        f'<div role="listitem" style="--c:{c}"><i>{i+1}</i><b>{t}</b><span>{d}</span></div>'
        for i,(c,t,d) in enumerate(items)
    )+'</div>'
def kv(pairs): return '<dl class="kv">'+''.join(f'<dt>{a}</dt><dd>{b}</dd>' for a,b in pairs)+'</dl>'
BKC=[('#b45309','#7c2d12'),('#be123c','#7f1d1d'),('#0f766e','#134e4a'),('#4338ca','#1e1b4b'),('#7e22ce','#3b0764'),('#0369a1','#0c4a6e'),('#a16207','#713f12')]
def big5(items): return '<div class="big5">'+''.join(f'<a href="{h}" style="--c1:{BKC[i%7][0]};--c2:{BKC[i%7][1]}"><span class="e">{e}</span><span class="t">{t}</span><span class="s">{s}</span></a>' for i,(h,e,t,s) in enumerate(items))+'</div>'
def P(*ps): return ''.join(f'<p>{p}</p>' for p in ps)
def UL(*xs): return '<ul>'+''.join(f'<li>{x}</li>' for x in xs)+'</ul>'
def hl(t,c='g'): return f'<mark class="{c}">{t}</mark>'
import glob as _g
_ALL=None
def _alltext():
    global _ALL
    if _ALL is None:
        _ALL=re.sub(r'\^\d+','',''.join(open(f,encoding='utf-8').read() for f in [f'{CCI}/heidelberg.json',f'{CCI}/belgic.json',f'{CCI}/dort.json',f'{CCI}/creeds.json']))
    return _ALL
def QI(text,url,label=''):
    """正文中内嵌的信条短语（逐字，纳入在线核对）"""
    if 'ccifellowship' in url: assert text in _alltext(), ('QI not found',text)
    USED.append(('INL',label or text[:12],url,text))
    return f'「<a class="qi" href="{url}" target="_blank" rel="noopener" title="CCI 原文">{esc(text)}</a>」'
def HCu(n): return HCQ[n]['url']
def BCu(n): return BCA[n]['url']
def DTu(h,n): return [x for x in DH[h]['articles'] if x['number']==int(n)][0]['url']
# ---------- 笔记标记 / 视频 / 图例 ----------
def mk(t,k='core'):
    """高亮：core教义 / vs钥节 / bg背景 / app应用 / ch基督圣约 / hard难点"""
    return f'<mark class="mk {k}">{t}</mark>'
def un(t,k='core',wavy=False):
    return f'<span class="un {k}{" wavy" if wavy else ""}">{t}</span>'
def call(k,title,body):
    return f'<aside class="call {k}"><div class="chd">{title}</div><div class="cbd">{body}</div></aside>'
MARKLEGEND=('<div class="nleg" role="note"><h4>欧陆改革宗语义标记图例（右上角 🎨 内可一键切换 10 套风格或关闭 · 快捷键 M）</h4><ul>'
    '<li><span class="mk mk-core">本质核心</span> 神的属性、中心论题与基督成全</li>'
    '<li><span class="mk mk-cov">圣约救赎</span> 恩典之约、女人的后裔、逾越节、代赎与会幕</li>'
    '<li><span class="mk mk-logic">逻辑连接词</span> 因为、所以、然而、乃、以致、虽然…却</li>'
    '<li><span class="mk mk-struct">结构层次词</span> 十个后代、五祭、两块法版、三重区分与功用</li>'
    '<li><span class="mk mk-warn">对照警诫</span> 堕落、悖逆、拜偶像、倒毙旷野与近东异教对照</li>'
    '<li><span class="mk mk-grat">感恩回应</span> 敬拜、顺服、爱神爱人、圣洁生活与传给后代</li>'
    '</ul></div>')
BOTTOM_LEGEND=chips(('⭐ 重点','g'),('🧩 难点','r'),('✝️ 指向基督','v'),('🤝 圣约','t'),('🏺 真实背景','s'),('🌍 近东文化','o'),('🌱 应用','n'),('📜 信条原文（CCI 逐字）',''))+MARKLEGEND
LEGEND=''
VIDEOS={
 'gen1':('nGpETp-p-4Y','创世记 1–11章','圣经工程官方普通话概述（约5分钟）'),
 'gen2':('z47Z_FNblgM','创世记 12–50章','圣经工程官方普通话概述（约4分钟）'),
 'exo1':('veEkSQlZvOI','出埃及记 1–18章','圣经工程官方普通话概述（约5分钟）'),
 'exo2':('q8bIxml3XhE','出埃及记 19–40章','圣经工程官方普通话概述（约5分钟）'),
 'lev':('1RULLrxqbqE','利未记','圣经工程官方普通话概述（约7分钟）'),
 'num':('7NhEnritZKA','民数记','圣经工程官方普通话概述（约5分钟）'),
 'deu':('h4mYierOEGU','申命记','圣经工程官方普通话概述（约6分钟）'),
}
def video(*keys,lead='点击封面播放。'):
    figs=[]
    for k in keys:
        i,title,note=VIDEOS[k]
        figs.append(
            f'<figure class="yt" data-yt="{i}">'
            f'<button type="button" class="ytbtn" aria-label="播放：{esc(title)}">'
            f'<img src="https://i.ytimg.com/vi/{i}/hqdefault.jpg" alt="" width="480" height="360" loading="lazy" decoding="async">'
            f'<span class="play" aria-hidden="true">▶</span><b>{esc(title)}</b></button>'
            f'<figcaption>📹 {esc(note)} · <a href="https://www.youtube.com/watch?v={i}" target="_blank" rel="noopener">在 YouTube 打开</a></figcaption></figure>')
    return (f'<div class="vidsec"><p class="note">{lead}</p><div class="vidgrid">{"".join(figs)}</div></div>')


COMMON_NOTES = (
  UL(
    '信经与三项联合信条原文<b>逐字</b>取自 <a href="https://ccifellowship.org" target="_blank" rel="noopener">ccifellowship.org</a> 基督教华人网络团契《敬拜手册》，发布前在线逐条核对。标「CCI 原文」者为引文；标「本站概括」「要旨」者不是原文。',
    'CCI《圣经故事》第一册第23–30章原页返回404，本站未引用。',
    '文中加引号或引文框的经文按<b>和合本</b>核对。点击经文出处弹出<b>和合本修订版（2010）</b>，经文离线打包自信望爱 <a href="https://bible.fhl.net" target="_blank" rel="noopener">bible.fhl.net</a> JSON API（<code>version=rcuv</code>，<code>gb=1</code> 简体）。未能取得的经节只显示出处与在线链接，<b>不编造经文</b>。',
    '地图有三层：① 离线情景示意图（本站绘制）；② 离线概念方位图与 Natural Earth（公有领域）地理底图；③ 自托管 Leaflet 实时地图，可在 OSM、Humanitarian OSM、CARTO、Esri、OpenTopoMap 等九种无需密钥的底图间切换，瓦片失败自动换源。古代地点多为学界通行推定。',
    '动画概述为圣经工程（BibleProject）官方普通话频道，经核验后以点击方式嵌入（youtube-nocookie），不自动加载播放器；本站神学立场以欧陆改革宗三项联合信条为准。',
    '图标记忆地图的短标题、完整标题与图标为本站学习辅助，不是信条或圣经原文；一屏图块与完整标题均完整显示、不加省略号。图块可点开看要点并跳到相关段落。',
    '本站为学习用途的个人整理。完整核对报告、参考网站与版本历史见 <a href="sources.html">来源与核对</a>。'
  )
)
def notes_part(*extras):
    """页面最底部可折叠的「资料来源与说明」。extras 为本页专有说明（字符串或已是 HTML）。"""
    extra=''
    if extras:
        bits=[]
        for x in extras:
            if not x: continue
            bits.append(x if str(x).lstrip().startswith('<') else f'<p>{x}</p>')
        extra='<div class="src-extra">'+''.join(bits)+'</div>'
    body = (extra + '<p class="src-k">卡片与笔记标记图例</p>' + BOTTOM_LEGEND
            + '<p class="src-k">通用说明</p>' + COMMON_NOTES
            + P('<a href="sources.html">🔗 完整核对报告、术语表与版本历史</a>'))
    return (part('p-notes','📎','资料来源与说明','#64748b','#0ea5e9')
            + '<div class="notes-box" id="notes">' + fold('展开资料来源、图例与说明', body, False) + '</div>'
            + endpart())

# -*- coding: utf-8 -*-
"""v6 新增可视化：创世记家谱图、利未记礼仪年历图、三项联合信条 × 五经主题矩阵。"""
import html as _h

def _wrap_vis(title, svg_html, cap=''):
    return (f'<figure class="vis-svg"><div class="zoom-bar"><button type="button" class="zoom-btn">🔍 放大查看（支持缩放/拖动）</button></div>'
            f'{svg_html}<figcaption>{_h.escape(cap or title)}（点击可放大；节点可点按跳转章节）</figcaption></figure>')

def svg_primeval_genealogy(prefix=''):
    """创世记 5、10、11、36 章：从亚当到亚伯拉罕的应许后裔线（对比以扫/以东）。"""
    p = prefix
    svg = f'''<svg viewBox="0 0 1060 440" role="img" aria-label="创世记上古家谱与应许后裔线（创5、10、11、36）">
<defs><linearGradient id="vis-gen1-bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#111834"/><stop offset="1" stop-color="#1d2440"/></linearGradient></defs>
<rect width="1060" height="440" rx="18" fill="url(#vis-gen1-bg)"/>
<text x="530" y="34" text-anchor="middle" fill="#fff" font-size="21" font-weight="800">创世记上古家谱：女人后裔的应许之线（创5 · 10 · 11 · 36）</text>
<text x="530" y="56" text-anchor="middle" fill="#cbd5e1" font-size="13">金线＝弥赛亚应许支系（创3:15 → 塞特 → 挪亚 → 闪 → 亚伯兰）；虚线＝列国与旁支对照</text>
<!-- Main Messianic Spine -->
<line x1="95" y1="145" x2="965" y2="145" stroke="#f5c451" stroke-width="4"/>
<!-- Nodes on Spine -->
<a href="{p}#ch-5"><g transform="translate(40,108)"><rect width="110" height="72" rx="12" fill="#2a2244" stroke="#f5c451" stroke-width="2"/><text x="55" y="28" text-anchor="middle" fill="#fde68a" font-size="15" font-weight="800">亚当 · 塞特</text><text x="55" y="49" text-anchor="middle" fill="#cbd5e1" font-size="11.5">创5:1–8</text><text x="55" y="64" text-anchor="middle" fill="#93c5fd" font-size="10.5">求告主名</text></g></a>
<a href="{p}#ch-5"><g transform="translate(185,108)"><rect width="115" height="72" rx="12" fill="#2a2244" stroke="#f5c451" stroke-width="2"/><text x="57" y="28" text-anchor="middle" fill="#fde68a" font-size="15" font-weight="800">以诺 · 玛土撒拉</text><text x="57" y="49" text-anchor="middle" fill="#cbd5e1" font-size="11.5">创5:21–27</text><text x="57" y="64" text-anchor="middle" fill="#93c5fd" font-size="10.5">与神同行</text></g></a>
<a href="{p}#ch-6"><g transform="translate(335,108)"><rect width="110" height="72" rx="12" fill="#1e3a5f" stroke="#f5c451" stroke-width="2.5"/><text x="55" y="28" text-anchor="middle" fill="#fff" font-size="16" font-weight="800">挪 亚</text><text x="55" y="49" text-anchor="middle" fill="#bae6fd" font-size="11.5">创6–9</text><text x="55" y="64" text-anchor="middle" fill="#fde68a" font-size="10.5">方舟与彩虹之约</text></g></a>
<a href="{p}#ch-10"><g transform="translate(480,108)"><rect width="110" height="72" rx="12" fill="#2a2244" stroke="#f5c451" stroke-width="2.5"/><text x="55" y="28" text-anchor="middle" fill="#fde68a" font-size="16" font-weight="800">闪（Shem）</text><text x="55" y="49" text-anchor="middle" fill="#cbd5e1" font-size="11.5">创9:26；11:10</text><text x="55" y="64" text-anchor="middle" fill="#a7f3d0" font-size="10.5">耶和华闪的神</text></g></a>
<a href="{p}#ch-11"><g transform="translate(625,108)"><rect width="115" height="72" rx="12" fill="#2a2244" stroke="#f5c451" stroke-width="2"/><text x="57" y="28" text-anchor="middle" fill="#fde68a" font-size="15" font-weight="800">希伯 → 法勒</text><text x="57" y="49" text-anchor="middle" fill="#cbd5e1" font-size="11.5">创11:14–19</text><text x="57" y="64" text-anchor="middle" fill="#cbd5e1" font-size="10.5">巴别分散后</text></g></a>
<a href="{p}#ch-11"><g transform="translate(775,108)"><rect width="100" height="72" rx="12" fill="#2a2244" stroke="#f5c451" stroke-width="2"/><text x="50" y="28" text-anchor="middle" fill="#fde68a" font-size="15" font-weight="800">他 拉</text><text x="50" y="49" text-anchor="middle" fill="#cbd5e1" font-size="11.5">创11:27</text><text x="50" y="64" text-anchor="middle" fill="#cbd5e1" font-size="10.5">吾珥 → 哈兰</text></g></a>
<a href="{p}#ch-12"><g transform="translate(910,104)"><rect width="118" height="80" rx="14" fill="#4c1d95" stroke="#f5c451" stroke-width="3"/><text x="59" y="30" text-anchor="middle" fill="#fff" font-size="16" font-weight="800">亚伯拉罕</text><text x="59" y="51" text-anchor="middle" fill="#fde68a" font-size="11.5">创12–25</text><text x="59" y="68" text-anchor="middle" fill="#ddd6fe" font-size="10.5">万族得福之约</text></g></a>
<!-- Side Branches (Contrast) -->
<line x1="95" y1="180" x2="95" y2="265" stroke="#f87171" stroke-width="2" stroke-dasharray="5 5"/>
<a href="{p}#ch-4"><g transform="translate(30,265)"><rect width="145" height="62" rx="10" fill="rgba(248,113,113,.15)" stroke="#f87171"/><text x="72" y="25" text-anchor="middle" fill="#fecaca" font-size="13.5" font-weight="700">该隐支系（创4）</text><text x="72" y="46" text-anchor="middle" fill="#cbd5e1" font-size="11.5">建城与技艺，却远离神</text></g></a>

<line x1="390" y1="180" x2="390" y2="265" stroke="#60a5fa" stroke-width="2" stroke-dasharray="5 5"/>
<a href="{p}#ch-10"><g transform="translate(245,265)"><rect width="290" height="62" rx="10" fill="rgba(96,165,250,.15)" stroke="#60a5fa"/><text x="145" y="25" text-anchor="middle" fill="#bfdbfe" font-size="13.5" font-weight="700">含与雅弗 · 万国宗谱（创10 七十国）</text><text x="145" y="46" text-anchor="middle" fill="#cbd5e1" font-size="11.5">埃及、巴比伦、迦南、海岛列邦皆同出一源</text></g></a>

<line x1="825" y1="180" x2="670" y2="265" stroke="#fb923c" stroke-width="2" stroke-dasharray="5 5"/>
<a href="{p}#ch-19"><g transform="translate(570,265)"><rect width="195" height="62" rx="10" fill="rgba(251,146,60,.15)" stroke="#fb923c"/><text x="97" y="25" text-anchor="middle" fill="#fed7aa" font-size="13.5" font-weight="700">罗得 → 摩押·亚扪</text><text x="97" y="46" text-anchor="middle" fill="#cbd5e1" font-size="11.5">创13、19 河东近邻</text></g></a>

<line x1="969" y1="184" x2="905" y2="265" stroke="#2dd4bf" stroke-width="2" stroke-dasharray="5 5"/>
<a href="{p}#ch-36"><g transform="translate(795,265)"><rect width="235" height="62" rx="10" fill="rgba(45,212,191,.15)" stroke="#2dd4bf"/><text x="117" y="25" text-anchor="middle" fill="#99f6e4" font-size="13.5" font-weight="700">以实玛利（25）· 以扫/以东（36）</text><text x="117" y="46" text-anchor="middle" fill="#cbd5e1" font-size="11.5">先成大国与诸王，显明恩典拣选</text></g></a>

<text x="530" y="388" text-anchor="middle" fill="#e2e8f0" font-size="13.5">创世记十份「后代记」（tôlĕdôt）像漏斗一样：从全宇宙收束到亚伯拉罕一家，为要使万族得福（创12:3；路3:23–38）。</text>
<text x="530" y="414" text-anchor="middle" fill="#94a3b8" font-size="12">点击任意方框可跳转到对应章节导读</text>
</svg>'''
    return _wrap_vis('创世记上古家谱与应许后裔线（创5、10、11、36）', svg)

def svg_patriarch_tribes(prefix=''):
    """亚伯拉罕 — 以撒 — 雅各 — 十二支派谱系图（创25–50）。"""
    p = prefix
    tribes_l = [('流便','长子失位','#94a3b8',49),('西缅','散居','#94a3b8',49),('利未','祭司支派','#2dd4bf',49),('犹大','👑 君王与弥赛亚','#f5c451',49),('以萨迦','勤劳','#60a5fa',49),('西布伦','海口','#60a5fa',49)]
    tribes_r = [('但','审判','#fb923c',49),('拿弗他利','嘉美','#fb923c',49),('迦得','争战','#fb923c',49),('亚设','肥美','#fb923c',49),('约瑟','以法莲·玛拿西（双份）','#4ade80',48),('便雅悯','小弟·保罗支派','#a78bfa',35)]
    row1 = ''.join(f'<a href="{p}#ch-{ch}"><g transform="translate({36+i*166},255)"><rect width="152" height="62" rx="10" fill="rgba(255,255,255,.06)" stroke="{c}" stroke-width="{"2.5" if n=="犹大" else "1.5"}"/><text x="76" y="26" text-anchor="middle" fill="{c}" font-size="14.5" font-weight="800">{n}</text><text x="76" y="47" text-anchor="middle" fill="#cbd5e1" font-size="11.5">{s}</text></g></a>' for i,(n,s,c,ch) in enumerate(tribes_l))
    row2 = ''.join(f'<a href="{p}#ch-{ch}"><g transform="translate({36+i*166},336)"><rect width="152" height="62" rx="10" fill="rgba(255,255,255,.06)" stroke="{c}" stroke-width="{"2.5" if n=="约瑟" else "1.5"}"/><text x="76" y="26" text-anchor="middle" fill="{c}" font-size="14.5" font-weight="800">{n}</text><text x="76" y="47" text-anchor="middle" fill="#cbd5e1" font-size="11.5">{s}</text></g></a>' for i,(n,s,c,ch) in enumerate(tribes_r))
    svg = f'''<svg viewBox="0 0 1060 445" role="img" aria-label="亚伯拉罕至以色列十二支派谱系图">
<defs><linearGradient id="vis-gen2-bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#131936"/><stop offset="1" stop-color="#221933"/></linearGradient></defs>
<rect width="1060" height="445" rx="18" fill="url(#vis-gen2-bg)"/>
<text x="530" y="34" text-anchor="middle" fill="#fff" font-size="21" font-weight="800">亚伯拉罕 → 以撒 → 雅各（以色列）→ 十二支派谱系图</text>
<text x="530" y="56" text-anchor="middle" fill="#cbd5e1" font-size="13">应许之约经过三代族长，长成十二支派的圣约会众；王权归犹大（创49:10），长子双份归约瑟（创48）</text>
<!-- Top 3 Patriarchs -->
<line x1="250" y1="106" x2="810" y2="106" stroke="#f5c451" stroke-width="3.5"/>
<a href="{p}#ch-17"><g transform="translate(130,76)"><rect width="180" height="60" rx="12" fill="#2e2452" stroke="#f5c451" stroke-width="2"/><text x="90" y="27" text-anchor="middle" fill="#fde68a" font-size="16" font-weight="800">亚伯拉罕 · 撒拉</text><text x="90" y="48" text-anchor="middle" fill="#cbd5e1" font-size="11.5">信心之父（创12–25）</text></g></a>
<a href="{p}#ch-24"><g transform="translate(440,76)"><rect width="180" height="60" rx="12" fill="#2e2452" stroke="#f5c451" stroke-width="2"/><text x="90" y="27" text-anchor="middle" fill="#fde68a" font-size="16" font-weight="800">以撒 · 利百加</text><text x="90" y="48" text-anchor="middle" fill="#cbd5e1" font-size="11.5">应许之子（创21–27）</text></g></a>
<a href="{p}#ch-32"><g transform="translate(750,76)"><rect width="185" height="60" rx="12" fill="#4c1d95" stroke="#f5c451" stroke-width="2.5"/><text x="92" y="27" text-anchor="middle" fill="#fff" font-size="16" font-weight="800">雅各（以色列）</text><text x="92" y="48" text-anchor="middle" fill="#fde68a" font-size="11.5">十二支派之父（创25–49）</text></g></a>
<!-- Four Mothers Strip -->
<line x1="842" y1="136" x2="842" y2="165" stroke="#f5c451" stroke-width="2.5"/>
<line x1="180" y1="165" x2="880" y2="165" stroke="#a78bfa" stroke-width="2"/>
<a href="{p}#ch-29"><g transform="translate(65,176)"><rect width="295" height="44" rx="10" fill="rgba(245,196,81,.16)" stroke="#f5c451"/><text x="147" y="27" text-anchor="middle" fill="#fde68a" font-size="12.5" font-weight="800">利亚（6子：流便·西缅·利未·犹大等）</text></g></a>
<a href="{p}#ch-30"><g transform="translate(380,176)"><rect width="150" height="44" rx="10" fill="rgba(251,146,60,.16)" stroke="#fb923c"/><text x="75" y="27" text-anchor="middle" fill="#fed7aa" font-size="13" font-weight="700">辟拉（但·拿弗他利）</text></g></a>
<a href="{p}#ch-30"><g transform="translate(555,176)"><rect width="150" height="44" rx="10" fill="rgba(251,146,60,.16)" stroke="#fb923c"/><text x="75" y="27" text-anchor="middle" fill="#fed7aa" font-size="13" font-weight="700">悉帕（迦得·亚设）</text></g></a>
<a href="{p}#ch-30"><g transform="translate(730,176)"><rect width="235" height="44" rx="10" fill="rgba(74,222,128,.16)" stroke="#4ade80"/><text x="117" y="27" text-anchor="middle" fill="#bbf7d0" font-size="13.5" font-weight="800">拉结（2子：约瑟·便雅悯）</text></g></a>
<!-- 12 Tribes Grid -->
{row1}
{row2}
<text x="530" y="426" text-anchor="middle" fill="#cbd5e1" font-size="12.5">注：利未不占土地产业，由约瑟二子以法莲、玛拿西补足十二分地支派（创48:5；民1–2）。点击节点跳转对应章节。</text>
</svg>'''
    return _wrap_vis('亚伯拉罕至以色列十二支派谱系图（创25–50）', svg)

def svg_leviticus_calendar():
    """利未记 23 & 25 章：礼仪年历环形图（七大节期 + 安息日/安息年/禧年）。"""
    import math
    cx, cy = 330, 250
    feasts = [
        (-80, '① 逾越节', '正月14日', '基督作逾越羔羊', '#f87171', '林前5:7'),
        (-45, '② 除酵节', '正月15–21日', '除罪过圣洁生活', '#fb923c', '林前5:8'),
        (-10, '③ 初熟节', '献初熟禾捆', '基督复活初熟果子', '#f5c451', '林前15:20'),
        (35,  '④ 七七节/五旬节', '五十日后', '圣灵降临教会建立', '#4ade80', '徒2'),
        (120, '⑤ 吹角节', '七月初一', '警醒预备召聚会众', '#38bdf8', '帖前4:16'),
        (165, '⑥ 赎罪日', '七月初十', '大祭司进至圣所赎罪', '#a78bfa', '来9:11–12'),
        (210, '⑦ 住棚节', '七月15–22日', '神永远与民同住', '#f472b6', '启21:3'),
    ]
    nodes = []
    for deg, name, dt, ch, col, ref in feasts:
        rad = math.radians(deg)
        x = cx + 142 * math.cos(rad)
        y = cy + 142 * math.sin(rad)
        lx = cx + 174 * math.cos(rad)
        ly = cy + 174 * math.sin(rad)
        nodes.append(f'<line x1="{cx+95*math.cos(rad):.1f}" y1="{cy+95*math.sin(rad):.1f}" x2="{x:.1f}" y2="{y:.1f}" stroke="{col}" stroke-width="2.5" opacity=".75"/>')
        nodes.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="11" fill="{col}" stroke="#0b1024" stroke-width="2"/>')
        anc = 'start' if math.cos(rad) > 0.15 else ('end' if math.cos(rad) < -0.15 else 'middle')
        nodes.append(f'<text x="{lx:.1f}" y="{ly-3:.1f}" text-anchor="{anc}" fill="{col}" font-size="13.5" font-weight="800">{name}</text>')
        nodes.append(f'<text x="{lx:.1f}" y="{ly+13:.1f}" text-anchor="{anc}" fill="#cbd5e1" font-size="11">{dt} · {ch}</text>')
    svg = f'''<svg viewBox="0 0 1060 490" role="img" aria-label="利未记礼仪年历与七大节期环形图（利23、25）">
<defs><linearGradient id="vis-levcal-bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#111834"/><stop offset="1" stop-color="#231932"/></linearGradient></defs>
<rect width="1060" height="490" rx="18" fill="url(#vis-levcal-bg)"/>
<text x="530" y="34" text-anchor="middle" fill="#fff" font-size="21" font-weight="800">利未记礼仪年历：时间被圣约与救赎塑造（利23 · 25）</text>
<!-- Concentric Rings -->
<circle cx="{cx}" cy="{cy}" r="142" fill="none" stroke="rgba(255,255,255,.18)" stroke-width="18"/>
<circle cx="{cx}" cy="{cy}" r="102" fill="none" stroke="rgba(245,196,81,.32)" stroke-width="2" stroke-dasharray="6 4"/>
<circle cx="{cx}" cy="{cy}" r="82" fill="#182246" stroke="#f5c451" stroke-width="2.5"/>
<text x="{cx}" y="{cy-16}" text-anchor="middle" fill="#fde68a" font-size="16" font-weight="800">每七日安息日</text>
<text x="{cx}" y="{cy+6}" text-anchor="middle" fill="#e2e8f0" font-size="12">（利23:3 圣会根基）</text>
<text x="{cx}" y="{cy+28}" text-anchor="middle" fill="#93c5fd" font-size="11.5">春季四节：已成全</text>
<text x="{cx}" y="{cy+45}" text-anchor="middle" fill="#f472b6" font-size="11.5">秋季三节：终末指向</text>
{"".join(nodes)}
<!-- Right Panel: Sabbath Year & Jubilee -->
<rect x="672" y="78" width="375" height="170" rx="14" fill="rgba(45,212,191,.12)" stroke="#2dd4bf"/>
<text x="842" y="108" text-anchor="middle" fill="#5eead4" font-size="16" font-weight="800">春季四节（尼散月—西弯月）</text>
<text x="672" y="136" fill="#e2e8f0" font-size="13.5">• 逾越节 + 除酵节：救赎脱离奴役（利23:5–8）</text>
<text x="672" y="164" fill="#e2e8f0" font-size="13.5">• 初熟节：收割的起头，预表基督复活（23:10）</text>
<text x="672" y="192" fill="#e2e8f0" font-size="13.5">• 七七节（五旬节）：收割满盈，圣灵降临（23:15）</text>
<text x="672" y="226" fill="#fde68a" font-size="12.5">→ 对应基督第一次降临：受死、复活、赐下圣灵</text>

<rect x="672" y="268" width="375" height="186" rx="14" fill="rgba(167,139,250,.14)" stroke="#a78bfa"/>
<text x="842" y="298" text-anchor="middle" fill="#ddd6fe" font-size="16" font-weight="800">秋季三节 + 安息年与禧年（利25）</text>
<text x="672" y="326" fill="#e2e8f0" font-size="13.5">• 七月（提斯利月）：吹角 → 赎罪日 → 住棚节</text>
<text x="672" y="354" fill="#e2e8f0" font-size="13.5">• 第 7 年安息年：地享安息，显明地属耶和华</text>
<text x="672" y="382" fill="#e2e8f0" font-size="13.5">• 第 50 年禧年（赎罪日吹角）：债免、奴释、归业</text>
<text x="672" y="416" fill="#f5c451" font-size="12.5">→ 路4:18–21：基督宣告「耶和华悦纳人的禧年」</text>
<text x="672" y="438" fill="#cbd5e1" font-size="12">→ 终末指向新天新地神人永住（启21:3）</text>
</svg>'''
    return _wrap_vis('利未记礼仪年历环形图：七大节期与安息年/禧年（利23、25）', svg)

def svg_confessions_matrix():
    """三项联合信条 × 摩西五经八大主题对照矩阵图。"""
    themes = [
        ('创造与护理','创1–2','第9–10主日 (Q26–28)','第12–13条','—'),
        ('堕落与原罪','创3；6:5','第3–4主日 (Q6–11)','第14–15条','第3–4项 第1–3条'),
        ('恩典之约与后裔','创3:15；15；17','第6主日 (Q19)','第17、34条','第1项 第7条'),
        ('律法与十诫','出20；申5','第34–44主日 (Q92–115)','第25条','第3–4项 第4–5条'),
        ('献祭与赎罪','利1–7；16','第5–6、15–16主日','第20–21、25条','第2项 第1–8条'),
        ('圣礼与割礼/逾越','创17；出12','第25–30主日 (Q65–82)','第33–35条','—'),
        ('主权拣选与保守','创25:23；出33:19','第1、21主日 (Q1,54)','第16条','第1、5项 全文'),
        ('感恩与圣洁生活','利19；申6:5','第32–52主日 (Q86–129)','第24条','第5项 第12–13条'),
    ]
    rows = []
    for i,(th,ref,hc,bc,dt) in enumerate(themes):
        y = 104 + i*44
        bg = 'rgba(255,255,255,.04)' if i%2==0 else 'rgba(255,255,255,.08)'
        rows.append(f'<rect x="24" y="{y}" width="1012" height="40" rx="8" fill="{bg}"/>')
        rows.append(f'<text x="42" y="{y+25}" fill="#fde68a" font-size="14" font-weight="800">{th}</text>')
        rows.append(f'<text x="225" y="{y+25}" fill="#93c5fd" font-size="13">{ref}</text>')
        rows.append(f'<text x="390" y="{y+25}" fill="#bbf7d0" font-size="13">{hc}</text>')
        rows.append(f'<text x="645" y="{y+25}" fill="#ddd6fe" font-size="13">{bc}</text>')
        rows.append(f'<text x="840" y="{y+25}" fill="#fed7aa" font-size="13">{dt}</text>')
    svg = f'''<svg viewBox="0 0 1060 475" role="img" aria-label="三项联合信条与摩西五经八大主题对照矩阵">
<defs><linearGradient id="vis-confm-bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#111834"/><stop offset="1" stop-color="#1f1b38"/></linearGradient></defs>
<rect width="1060" height="475" rx="18" fill="url(#vis-confm-bg)"/>
<text x="530" y="34" text-anchor="middle" fill="#fff" font-size="21" font-weight="800">欧陆改革宗三项联合信条 × 摩西五经主题总矩阵</text>
<text x="530" y="55" text-anchor="middle" fill="#cbd5e1" font-size="13">一份图看懂海德堡（牧养安慰）、比利时（系统教义）、多特（恩典主权）如何共同扎根于五经</text>
<!-- Header Row -->
<rect x="24" y="68" width="1012" height="32" rx="8" fill="rgba(245,196,81,.2)"/>
<text x="42" y="89" fill="#fff" font-size="13.5" font-weight="800">五经神学主题</text>
<text x="225" y="89" fill="#fff" font-size="13.5" font-weight="800">核心经文</text>
<text x="390" y="89" fill="#4ade80" font-size="13.5" font-weight="800">海德堡要理问答 (1563)</text>
<text x="645" y="89" fill="#a78bfa" font-size="13.5" font-weight="800">比利时信条 (1561)</text>
<text x="840" y="89" fill="#fb923c" font-size="13.5" font-weight="800">多特信经 (1618–19)</text>
{"".join(rows)}
</svg>'''
    return _wrap_vis('三项联合信条 × 摩西五经八大主题对照矩阵', svg)

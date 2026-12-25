# -*- coding: utf-8 -*-
from lib import *
import re
import iconmap
U={k:CR[k]['url'] for k in CR}
def C(k,frag): 
    assert frag in CR[k]['text'],frag
    return QI(frag,U[k],k)
def lines(k):
    t=CR[k]['text']
    if k=='athanasian':
        parts=re.split(r'(?=\b\d{1,2}\) )',t.replace('\n\n',' '))
        return [p.strip() for p in parts if p.strip()]
    return [p.strip() for p in t.split('\n\n') if p.strip()]
def first(l):
    l=re.sub(r'^\d+\)\s*','',l)
    cl=[c for c in re.split(r'[，；。、！!：]',l) if c.strip()]
    return ''.join(c.strip()[0] for c in cl)
def _wrap_clauses(k, idx, l):
    if k == 'apostles':
        if idx == 1: return f'<p class="cl ca" id="apostles-1">{esc(l)}</p>'
        if idx == 2:
            parts = l.split('；')
            spans = []
            for j, pt in enumerate(parts):
                sep = '；' if j < len(parts) - 1 else ''
                spans.append(f'<span class="ca" id="apostles-{2+j}">{esc(pt)}{sep}</span>')
            return '<p class="cl">' + ''.join(spans) + '</p>'
        return f'<p class="cl ca" id="apostles-{idx+5}">{esc(l)}</p>'
    if k == 'nicene':
        if idx == 1: return f'<p class="cl ca" id="nicene-1">{esc(l)}</p>'
        if idx == 2:
            parts = l.split('；')
            s2 = esc(parts[0]) + '；'
            s3 = esc(parts[1]) + '；'
            s4 = '；'.join(esc(x) for x in parts[2:])
            return f'<p class="cl"><span class="ca" id="nicene-2">{s2}</span><span class="ca" id="nicene-3">{s3}</span><span class="ca" id="nicene-4">{s4}</span></p>'
        if idx == 3:
            i5 = l.find('他为了我们')
            p5, rest = l[:i5], l[i5:]
            parts = rest.split('；')
            s6 = esc(parts[0]) + '；' + esc(parts[1]) + '；'
            s7 = esc(parts[2]) + '；'
            s8 = '；'.join(esc(x) for x in parts[3:])
            return f'<p class="cl"><span class="ca" id="nicene-5">{esc(p5)}</span><span class="ca" id="nicene-6">{s6}</span><span class="ca" id="nicene-7">{s7}</span><span class="ca" id="nicene-8">{s8}</span></p>'
        if idx == 4:
            parts = l.split('；')
            s9 = esc(parts[0]) + '；'
            s10 = '；'.join(esc(x) for x in parts[1:])
            return f'<p class="cl"><span class="ca" id="nicene-9">{s9}</span><span class="ca" id="nicene-10">{s10}</span></p>'
        return f'<p class="cl ca" id="nicene-{idx+6}">{esc(l)}</p>'
    m = re.match(r"^(\d+)\)\s*(.*)$", l, re.S)
    inner = f'<span class=n>{m[1]}</span>{esc(m[2])}' if m else esc(l)
    return f'<p class="cl ca" id="athanasian-{idx}">{inner}</p>'

def reader(k,icon,sub):
    L=lines(k); USED.append(('CREED',k,U[k],CR[k]['text']))
    cls=''.join(_wrap_clauses(k, i, l) for i, l in enumerate(L, 1))
    fl=''.join(f'<div>{esc(first(l))}</div>' for l in L)
    return (f'<div class="creedbox" id="r-{k}"><div class="rbar"><button type="button" data-m="mask">🙈 遮盖背诵（点句显示）</button><button type="button" data-m="first">🔤 首字提示</button><button type="button" data-m="big">🔍 放大</button><button type="button" data-m="small">🔎 缩小</button><button type="button" data-m="speak">🔊 朗读</button><button type="button" data-m="copy">📋 复制全文</button></div>'
            f'<div class="creed"><h3>{icon} {esc(CR[k]["title"])}</h3><div class="meta">{sub}</div>{cls}<div class="fl">{fl}</div></div></div>')
HERO=hero('✝️ 三大公教会信经 · 纯净背诵版 + 深度比较','三大信经 <small style="font-size:.5em;color:var(--mut)">Ecumenical Creeds</small>',
 '使徒信经、尼西亚信经、亚他那修信经——纯净背诵版，可遮盖、首字提示、朗读与放大。下方比较三者的异同、所针对的异端，以及<mark class="g">为什么需要三个而不是一个</mark>。',('✝️','🕊️','👑'))
S=[]
S.append(iconmap.block('creeds'))
S.append(part('p-recite','📖','纯净背诵'))
S.append(sec('apostles','🕊️','使徒信经（纯净背诵版）',reader('apostles','🕊️','约2–4世纪 · 起源于罗马教会的洗礼信条（古罗马信经）'),'#0ea5e9','#6366f1','01'))
S.append(sec('nicene','👑','尼西亚信经（纯净背诵版）',reader('nicene','👑','主后325年尼西亚会议 · 381年君士坦丁堡会议扩充（尼西亚-君士坦丁堡信经）'),'#a855f7','#ec4899','02'))
S.append(sec('athanasian','🔺','亚他那修信经（纯净背诵版）',reader('athanasian','🔺','约5–6世纪 · 拉丁西方教会（以亚他那修命名，并非其本人所写）'),'#f59e0b','#ef4444','03'))
S.append(endpart())
cmp=table(['比较项','使徒信经','尼西亚信经','亚他那修信经'],[
 ['形成','约2–4世纪由罗马的洗礼信条（古罗马信经）逐步定型；「使徒」是指内容合乎使徒教训，并非十二使徒所写','325 尼西亚会议（对付阿里乌）；381 君士坦丁堡会议扩充圣灵部分；「和子」（filioque）于589年托莱多会议在西方加入','约5–6世纪的拉丁文信经，承袭奥古斯丁的三一神学；中世纪归于亚他那修之名'],
 ['原始场合','洗礼时的信仰告白、教理问答','大公会议的教义定义；后来用于圣餐礼拜','教导与礼拜诵读（修院晨祷），作为正统信仰的规范'],
 ['结构','三一结构：父—子—圣灵（及教会与永生）','同样三一结构，但子与圣灵部分大大展开','两大部分：三位一体（3–28）＋ 道成肉身（29–41）'],
 ['长度与风格','最短，叙事性：讲述救恩历史','中等，带精确的神学术语','最长，分析性、对称句式，带警语（2、42）'],
 ['关键字句',C('apostles','创造天地的主')+'；'+C('apostles','受死，被埋葬，降在阴间'),C('nicene','受生却非被造，与父同质')+'；'+C('nicene','他从父和子而出'),C('athanasian','其位格不紊，其本质不分')+'；'+C('athanasian','乃是因神人二性合于一个位格')],
 ['主要针对的错误','诺斯底主义与马吉安（否认创造主就是父神、否认基督真实的肉身与受死）','阿里乌主义（子是受造的）；381：「敌圣灵派」（否认圣灵的神性）','撒伯流主义、阿里乌主义与三神论（三一）；亚波里拿留、聂斯脱利、欧迪奇（基督论）'],
 ['和五经的连结','「创造天地的主」——创1:1，抗拒马吉安把旧约的神与父神分开','「万物都是藉着他造的」——创1 与约1:1–3；「藉众先知说话」——摩西是先知（申18:15；34:10）','「一位神」——申6:4 示玛；三位格——创1:26「我们」（比利时信条第9条引此）'],
 ['海德堡/比利时信条','海德堡第22–58问逐句讲解','比利时信条第8–11条（三一、子、圣灵）','比利时信条第9条明确接受']])
S.append(part('p-cmp','⚖️','深度比较'))
S.append(sec('compare','⚖️','深度比较：一览表',cmp,'#14b8a6','#0ea5e9','04'))
S.append(sec('heresy','🛡️','它们回答了哪些异端？',
 table(['异端','时代/人物','主张','信经的回答（逐字）'],[
 ['诺斯底主义','2世纪','物质是恶的；创造世界的是低等神；基督只是「看似」有身体（幻影说）',C('apostles','我信神，全能的父，创造天地的主')+'；'+C('apostles','被钉在十字架上，受死，被埋葬')],
 ['马吉安（Marcion）','约140年，罗马','旧约的神是严厉的造物者，与耶稣所启示的慈爱之父不同；删除旧约','同上；比利时信条第9条点名的异端分子包括'+QI('马吉安、摩尼、帕克西亚、撒伯流、萨摩斯岛的保罗及亚流',BCu(9))+'。五经的创造主就是主耶稣基督的父'],
 ['阿里乌（Arius）','约318–325，亚历山大','「曾有一时子不存在」；子是最高的受造物',C('nicene','出于真神且是真神')+'；'+C('nicene','受生却非被造，与父同质')],
 ['敌圣灵派（马其顿派）','4世纪后期','圣灵是受造的能力，不是神',C('nicene','赐生命的主')+'；'+C('nicene','与父和子同受敬拜和尊崇')],
 ['撒伯流主义（形态论）','3世纪','父、子、圣灵只是同一位神的三种面貌',C('athanasian','其位格不紊')+'；'+C('athanasian','因为父是一位，子是一位，圣灵又是一位')],
 ['三神论','（相反的错误）','三位就是三个神',C('athanasian','但父、子、圣灵非三位神，乃一位神')],
 ['亚波里拿留','4世纪','基督没有人的理性灵魂，由神的道取代',C('athanasian','又是具有人的灵魂和肉体的完全的人')],
 ['聂斯脱利主义','5世纪（431以弗所会议）','基督的神性与人性被分得像两个位格',C('athanasian','基督仍是一位，而非两位')],
 ['欧迪奇主义（一性论）','5世纪（451迦克墩会议）','人性被神性吞没，两性混成一性',C('athanasian','并非因两质相混')]])
 +card('key','一句话记忆','<b>使徒信经</b>守住「创造主=父神，基督真受死」；<b>尼西亚信经</b>守住「子与父同质，圣灵是主」；<b>亚他那修信经</b>守住「三位不混、一体不分；二性不混、一位不分」。'),'#ef4444','#be123c','05'))
S.append(sec('same','🔗','相同之处',
 grid(card('key','同一个三一结构','三者都以父、子、圣灵的次序宣告信仰，对应主的洗礼命令（太28:19）。'),card('key','同一位基督的历史','三者都宣告：道成肉身、在本丢·彼拉多手下受难、复活、升天、坐在父右边、再来审判活人死人——信仰扎根在真实历史中。'),card('key','同一份盼望','身体复活与永生／「完全被更新的世界」／「所有死人都必身体复活」。'),card('conf','同被改革宗接受','比利时信条第9条说：'+QI('我们甘愿接受《使徒信经》、《尼西亚信经》和《亚他拿修信经》',BCu(9))+'。改革宗不是新宗教，而是大公（catholic）信仰的继承者。'),cls='g4')
 +BC(9,paras=[1,3]) ,'#22c55e','#0ea5e9','06'))
S.append(sec('diff','🧬','不同之处（为什么读起来不一样）',
 grid(card('hard','用词的发展','使徒信经说「神的独生子」，尼西亚信经加上「与父同质」（homoousios），亚他那修信经再分析「同永恒……同荣耀」。这不是新增启示，而是为了回应新问题而<mark class="r">更精确地说出圣经已有的真理</mark>。'),card('hard','圣灵部分','使徒信经只说'+C('apostles','我信圣灵')+'；尼西亚信经展开为「赐生命的主……同受敬拜」；亚他那修信经说'+C('athanasian','圣灵从父和子而出，非受造，也非受生')+'。'),card('hard','「降在阴间」','使徒信经与亚他那修信经有，尼西亚信经没有。海德堡第44问解释为基督在十字架上所受的地狱般的痛苦（参其原文）。'),card('hard','警语','只有亚他那修信经以「人若不信……都必永远沉沦」开头和结尾——意在强调正统的三一与基督论不是可有可无的细节。'),cls='g2')
 +HC(44),'#f97316','#b45309','07'))
S.append(sec('whythree','❓','为什么需要三个信经，而不是一个？',
 flow([('不同的功能','洗礼告白（使徒）／会议定义（尼西亚）／教导规范（亚他那修）',''),('历史的推进','每遇新的异端，教会就回到圣经，更精确地宣告','提前6:20'),('彼此补足','叙事（发生了什么）→ 本体（子是谁）→ 逻辑（如何思想三一与二性）',''),('大公的见证','东西方、不同世代共同承认的信仰',''),('「两三个见证」','「总要凭两三个人的口作见证，才可定案」（申19:15）——一个借用的比喻：三份见证共同为同一信仰作证','申19:15')])
 +grid(card('key','为什么不是只要一个「最完整」的？','① <b>使徒信经</b>短、可背、可在洗礼中宣认，适合每一位信徒与儿童；② <b>尼西亚信经</b>是东西方大公会议的共同信仰，是普世教会合一的标记；③ <b>亚他那修信经</b>最精确，却最长、偏重教导，不便于每次礼拜都诵读。三者各有场合，<mark class="g">合起来</mark>才完整呈现古代教会对圣经的忠实领受。'),card('cov','与三项联合信条的关系','三大信经是「大公」信仰的根基；三项联合信条（海德堡、比利时、多特）在这根基上承认宗教改革所恢复的福音（唯独恩典、唯独信心、唯独圣经）。海德堡第23问直接收录使徒信经，第24–58问逐条讲解。'),card('app','礼拜中的使用','许多欧陆改革宗教会在主日礼拜中诵读使徒信经，在圣餐或节期诵读尼西亚信经；亚他那修信经则适合于教导与研读。'),cls='g3')
 +HC(23)+HC(25),'#7c3aed','#0ea5e9','08'))
S.append(sec('pent','📜','信经与五经：每一句的旧约根基',
 table(['信经句子','五经根基','说明'],[[C('apostles','创造天地的主'),'创1:1；出20:11','创造主就是立约的神'],['「独一的神」（尼西亚）','申6:4','示玛'],['三一','创1:26；创1:2（神的灵）；创3:22','比利时信条第9条引用创1:26–27'],[C('nicene','万物都是藉着他造的'),'创1（神「说」）→ 约1:1–3','道'],['「因圣灵感孕，从童贞女马利亚所生」','创3:15「女人的后裔」','比利时信条第17–18条'],['受难','出12（逾越节羔羊）；利16（赎罪日）；民21（铜蛇）','代赎'],['复活','创22（来11:19）；出3:6（太22:32）','活人的神'],[C('nicene','他曾藉众先知说话'),'申18:15–18；民11:29','摩西是众先知的典范'],['圣而公之教会','创12:3；17:7；出19:6','万族、世代、祭司的国度'],['罪得赦免','出34:6–7；利16:30','赦罪之恩'],['永生、新世界','创2（伊甸）；利26:12','神与人同住（启21:3）']]),'#a16207','#7c2d12','09'))
S.append(endpart())
S.append(part('p-study','🌱','记忆'))
S.append(sec('mem','🧠','记忆卡与测验',flash([('使徒信经的三段？','父（创造）· 子（救赎）· 圣灵（成圣：教会、赦罪、复活、永生）'),('尼西亚信经关键词？','与父同质（homoousios）'),('亚他那修信经的两大部分？','三位一体（3–28）· 道成肉身（29–41）'),('filioque？','「和子」：圣灵从父和子而出（589 托莱多）'),('「其位格不紊」对付？','撒伯流主义'),('「其本质不分」对付？','阿里乌主义 / 三神论'),('「并非因两质相混」对付？','欧迪奇主义'),('「而非两位」对付？','聂斯脱利主义')])
 +quiz([('哪个信经源自罗马的洗礼信条？',['使徒信经','尼西亚信经','亚他那修信经','迦克墩信经'],0,'古罗马信经。'),('「受生却非被造」主要针对？',['诺斯底','阿里乌','撒伯流','欧迪奇'],1,'阿里乌说子是受造的。'),('比利时信条第几条接受三大信经？',['第1条','第9条','第25条','第37条'],1,'第9条。'),('亚他那修信经由谁所写？',['亚他那修本人','奥古斯丁','不详；约5–6世纪拉丁教会','路德'],2,'以亚他那修命名，非其本人所写。'),('马吉安的错误与五经关系最密切，因为他？',['否认圣灵','拒绝旧约的神就是父神','否认复活','否认教会'],1,'所以使徒信经宣告「全能的父，创造天地的主」。')]),'#ec4899','#8b5cf6','10'))
S.append(endpart())
S.append(notes_part('三大信经全文逐字取自 ccifellowship.org《敬拜手册》：'+UL('<a href="https://ccifellowship.org/books/book-of-praise/creeds/apostles-creed" target="_blank" rel="noopener">使徒信经</a>','<a href="https://ccifellowship.org/books/book-of-praise/creeds/nicene-creed" target="_blank" rel="noopener">尼西亚信经</a>','<a href="https://ccifellowship.org/books/book-of-praise/creeds/athanasian-creed" target="_blank" rel="noopener">亚他那修信经</a>'),))
BODY=''.join(S); TITLE='三大信经'; DESC='使徒信经、尼西亚信经、亚他那修信经纯净背诵版（CCI 逐字），以及深度比较：异同、所针对的异端、为何需要三个。'

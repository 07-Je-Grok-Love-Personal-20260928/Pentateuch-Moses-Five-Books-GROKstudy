# -*- coding: utf-8 -*-
from lib import *
import json,os
import iconmap, glossary
HERO=hero('🔗 来源 · 核对报告 · 版本','来源与核对','本站的信条引文全部来自 ccifellowship.org，并在发布前逐条在线核对；其他改革宗网站作为参考与背景资料。',('🔗','✅','📑'),'')
def build_body():
    S=[]
    S.append(iconmap.block('sources'))
    vf='verify.json'; v=json.load(open(vf)) if os.path.exists(vf) else None
    S.append(part('p-verify','✅','核对与原文'))
    if v:
        rows=[[esc(r['kind']),esc(str(r['id'])),f'<a href="{r["url"]}" target="_blank" rel="noopener">{esc(r["url"].replace("https://",""))}</a>','✅ 逐字相符' if r['ok'] else '⚠️ 未通过'] for r in v['items']]
        S.append(sec('verify','✅','逐字核对报告',P(f'核对时间：<b>{v["time"]}</b>（台北时间，UTC+8）。结果如下。核对步骤见本页底部说明。')
          +kv([('引文段落数',str(v['n'])),('逐字相符',str(v['ok'])),('未通过',str(v['n']-v['ok'])),('核对的原页数',str(v['pages']))])
          +fold('📋 展开完整核对清单',table(['类型','编号','原页','结果'],rows)),'#22c55e','#0ea5e9','01'))
    S.append(sec('cci','📜','主要来源：ccifellowship.org',table(['内容','网址'],[
     ['使徒信经','<a href="https://ccifellowship.org/books/book-of-praise/creeds/apostles-creed">ccifellowship.org/…/creeds/apostles-creed</a>'],['尼西亚信经','<a href="https://ccifellowship.org/books/book-of-praise/creeds/nicene-creed">ccifellowship.org/…/creeds/nicene-creed</a>'],['亚他那修信经','<a href="https://ccifellowship.org/books/book-of-praise/creeds/athanasian-creed">ccifellowship.org/…/creeds/athanasian-creed</a>'],['海德堡要理问答','<a href="https://ccifellowship.org/books/book-of-praise/confessions/heidelberg-catechism">ccifellowship.org/…/heidelberg-catechism</a>'],['比利时信条','<a href="https://ccifellowship.org/books/book-of-praise/confessions/the-belgic-confession">ccifellowship.org/…/the-belgic-confession</a>'],['多特信经','<a href="https://ccifellowship.org/books/book-of-praise/confessions/canons-of-dort">ccifellowship.org/…/canons-of-dort</a>'],['洗礼仪文','<a href="https://ccifellowship.org/books/book-of-praise/liturgical-forms/2">ccifellowship.org/…/liturgical-forms/2</a>'],['圣经故事（创世记—申命记）','<a href="https://ccifellowship.org/books/bible-story/1/1">ccifellowship.org/books/bible-story/1/1</a> 起']])
     ,'#a16207','#7c2d12','02'))
    S.append(endpart())
    S.append(part('p-ref','📚','参考与版本'))
    S.append(sec('refs','📚','参考网站与神学资源',UL(*[f'<a href="{u}" target="_blank" rel="noopener">{esc(t)}</a>' for t,u in [
     ('ccreformed.org（基督教华人改革宗教会）三项联合信条','https://www.ccreformed.org/threeforms/'),('reformedbeginner.net 为什么再版论如此有争议？','https://www.reformedbeginner.net/why-is-republication-so-controversial/'),('reformedbeginner.net 加尔文论新旧约的连续性','https://www.reformedbeginner.net/sacramental-scaffolding-calvin-on-the-continuity-of-the-old-and-new-covenants/'),('reformedbeginner.net 大公信经','https://www.reformedbeginner.net/ecumenical-creeds/'),('reformedbeginner.net 关于异端','https://www.reformedbeginner.net/all-about-heresy/'),('canrc.org 加拿大改革宗教会 · 合一','https://canrc.org/unity'),('urcna.org 联合改革宗教会 · 三项联合信条','https://www.urcna.org/threeforms'),('heritagereformed.com 传承改革宗教会 · 教义重点','https://heritagereformed.com/about-the-hrc/doctrinal-emphasis-major-teachings/'),('prca.org 新教改革宗教会 · 多特信经','https://www.prca.org/about/official-standards/creeds/three-forms-of-unity/canons-of-dordrecht'),('opc.org 正统长老会 · 信条','https://www.opc.org/confessions.html'),('canadianreformedseminary.ca 加拿大改革宗神学院','https://canadianreformedseminary.ca/about/who-we-are/'),('wts.edu 威斯敏斯特神学院 · 历史','https://www.wts.edu/about/history'),('crts.edu','https://crts.edu/en/intro/')]]),'#0ea5e9','#6366f1','03'))
    
    S.append(sec('ver','🏷️','版本历史',table(['版本','日期（台北时间）','说明'],[['v1.0.0','2026-10-23','首次发布：总览、五卷书、圣约神学、地图·时间线、三大信经、信条与五经、记忆中心、来源与核对报告。'],['v2.0.0','2026-11-14','新增多幅地图与情景示意图、可切换的实时底图（自托管 Leaflet + 自动换源）、笔记标记图例、圣经工程普通话点击播放概述、滚动与动画性能优化、更鲜明的配色与可视化。'],['v3.0.0','2026-11-14','三级可折叠目录（全站页面为一级），目录可拖动改宽并记住宽度；滚动与动画再次优化；章节编号与结构整理。'],['v4.0.0','2026-11-29','资料说明移至各页底部；经文出处可点击弹出和合本修订版（2010）；增补关键字、预表、会幕路径、悖逆模式、十诫与海德堡对照、新约引用；滚动再优化。'],['v5.0.0','2026-11-29','各模块增加可切换五种模式的图标记忆地图（一屏图块不截断、可点开要点）；创世记至申命记按章图块；总览、圣约、信经、信条主题、地图与时间线、记忆中心亦同；图块与切换动画。'],['v6.0.0','2026-12-25','新增五卷共187章逐章导读与精准章级跳转、各卷罪—救赎—感恩讨论题、希伯来关键词术语表、全站搜索、神的名字专题、创世记家谱图、利未记礼仪年历图、三项联合信条主题矩阵、页内可缩放示意图灯箱、三幅专用情景示意图、信经逐条锚点跳转、目录与正文编号完全统一、图例全移至页底、打印与浅色对比度优化。']]),'#7c3aed','#ec4899','05'))
    S.append(endpart())
    S.append(part('p-gloss','📖','希伯来关键词与神学术语表','#f59e0b','#0ea5e9'))
    S.append(sec('glossary','📖','希伯来关键词与神学术语表',glossary.render_glossary(),'#f59e0b','#0ea5e9','06'))
    S.append(endpart())
    S.append(part('p-guide','🧭','使用指南与阅读路线','#0ea5e9','#6366f1'))
    S.append(sec('read','🧭','如何使用本站：每卷书的七个角度',
        table(['角度','问的问题','页面中的标记'],[
            ['为什么写','给谁写？要解决什么问题？','⭐ 重点'],
            ['写了什么','大纲、流程图、故事线','流程图 / 时间线'],
            ['真实背景','考古、地理、年代','🏺 真实背景 / 地图'],
            ['近东文化','和周边民族有何异同？','🌍 近东文化'],
            ['圣经神学','这段如何走向基督？','✝️ 指向基督'],
            ['圣约神学','神与人的盟约关系怎样施行？','🤝 圣约'],
            ['应用与记忆','今天如何信、如何活？','🌱 应用 / 🧠 记忆 / 记忆卡 / 测验'],
        ])
        +grid(
            card('mem','学习路线建议','① 先读 <a href="index.html">摩西五经</a> 抓全局 → ② <a href="atlas.html">地图·时间线</a> 建立空间与时间 → ③ 依次深读五卷及逐章导读 → ④ <a href="covenant.html">圣约神学</a> 统整 → ⑤ <a href="creeds.html">三大信经</a> 背诵与比较 → ⑥ <a href="memory.html">记忆中心</a> 复习测验。'),
            card('app','操作提示','左侧 ☰ 目录可隐藏与拖动调宽（快捷键 T），支持 1/2/3/全部层级展开；顶栏可一键隐藏扩大阅读面积；🔍 全站搜索（快捷键 /）；🎯 聚焦核心卡片；🎨 切换 5 套高对比配色；点击任意经文出处弹出和合本修订版（2010），再次点击关闭。'),
            cls='g2'
        ),'#0ea5e9','#6366f1','07'))
    S.append(endpart())
    S.append(notes_part(
        P('核对方法：构建时记录每一处引文，在线抓取对应 CCI 原页，去除 HTML 标签、空白与脚注标记后，检查引文是否完整包含在原页文字中。'),
        P('「本站概括」「要旨」是本站总结，不是信条原文；标「CCI 原文」或附原页链接的才是逐字引用。'),
        P('经文引文框使用和合本（构建时由 getbible.net 的 cus 译本取得并核验）。点击出处弹出的是和合本修订版（2010），离线打包自信望爱 bible.fhl.net（version=rcuv，gb=1）。'),
        P('参考书目（背景）：O. T. Allis《The Five Books of Moses》(1943)；M. G. Kline《Treaty of the Great King》(1963)；G. Vos《Biblical Theology》(1948)；O. P. Robertson《The Christ of the Covenants》(1980)；加尔文《基督教要义》。'),
    ))
    return ''.join(S)
TITLE='导读与来源'; DESC='来源、逐字核对报告与版本历史。'

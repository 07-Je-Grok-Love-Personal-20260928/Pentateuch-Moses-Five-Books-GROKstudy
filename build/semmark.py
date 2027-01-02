# -*- coding: utf-8 -*-
"""
v10 Continental Reformed Pentateuch Semantic Annotator (摩西五经欧陆改革宗语义标记引擎)
- 6 semantic categories:
  1. mk-core   本质核心 (God's nature, core promise, Christ fulfillment, central thesis)
  2. mk-cov    圣约救赎 (Covenant of Grace/Works, Seed of the Woman, Passover, atonement, Tabernacle)
  3. mk-logic  逻辑连接词 (Causal, adversative, progressive logical connectors)
  4. mk-struct 结构层次词 (Structural markers: Toledot, five offerings, two tables, threefold law/uses)
  5. mk-warn   对照警诫 (Fall, idolatry, rebellion, wilderness failure, ANE contrast, polemics)
  6. mk-grat   感恩回应 (Worship, obedience, love of God & neighbor, gratitude, covenant nurture)
- Zero text mutation: never changes a single character of text; wraps matched phrases in <span class="mk mk-xxx">.
- Strict word-boundary guards: eliminates false matches such as 审判中保存 -> 中保, 约主前/大约/约瑟 -> 约.
- Verbatim safety: skips ALL verbatim CCI containers (.cq, .creedbox, .creed, .cl, .ca, .qi),
  bottom source notes (#p-notes), SVG/script/style/head/header/footer/nav/headings/links/buttons/summary.
"""
import re
from html.parser import HTMLParser

SEM_TERMS = (
    # 1. mk-core: 本质核心（神的属性、核心应许、基督成全、中心论题）
    [(w, 'mk-core') for w in [
        '自有永有', '独一真神', '永活的神', '全能的神', '创造主', '圣洁公义', '神的形像', '神的主权',
        '神的圣洁', '神的荣耀', '神的信实', '荣耀神', '唯独恩典', '唯独信心', '唯独基督', '唯独圣经',
        '因信称义', '唯独因信称义', '指向基督', '基督的预表', '唯一的中保', '唯一中保', '中保',
        '救赎主', '大先知', '大祭司', '君王', '三重职分', '三位一体', '真神真人', '神人二性',
        '道成肉身', '原福音', '救赎历史', '渐进启示', '律法与福音', '神人同住', '万族得福',
        '神的百姓', '核心在于', '本质在于', '真信心', '得救的确据', '独生子', '救恩', '称义',
        '成圣', '拣选', '预定', '护理', '赦罪', '安慰', '永生', '归算', '预表', '实体',
        '耶和华', '弥赛亚', '基督', '圣灵', '真神', '圣洁', '公义', '慈爱', '信实'
    ]] +
    # 2. mk-cov: 圣约救赎（恩典之约、工作之约、女人的后裔、代赎、逾越节、血约、会幕）
    [(w, 'mk-cov') for w in [
        '恩典之约', '工作之约', '行为之约', '生命之约', '救赎之约', '亚伯拉罕之约', '西奈之约',
        '摩西之约', '挪亚之约', '摩押之约', '大卫之约', '应许之约', '圣约更新', '西奈立约',
        '女人的后裔', '应许的后裔', '应许之地', '逾越节的羔羊', '逾越节羔羊', '逾越节', '血约',
        '立约', '盟约元首', '盟约记号', '盟约的记号', '盟约的祝福', '盟约的咒诅', '盟约', '圣约',
        '代赎', '赎罪日', '施恩座', '至圣所', '圣洁同住', '祭司国度', '祭司的国度', '替罪羊',
        '阿撒泻勒', '献祭制度', '洁净与圣洁', '会幕', '约柜', '割礼', '铜蛇', '磐石出水', '吗哪',
        '献祭', '宝血', '十字架', '流血', '复活', '圣礼', '洗礼', '圣餐', '记号与印记',
        '记号与印证', '新约', '旧约', '恩典', '应许', '救赎', '赎罪', '迦南', '西奈山', '伊甸'
    ]] +
    # 3. mk-struct: 结构层次词（五经脉络、后代、五祭、两块法版、三重区分/功用）
    [(w, 'mk-struct') for w in [
        '罪—救赎—感恩', '律法的三重区分', '律法的三重功用', '律法的第三功用', '三重区分', '三重功用',
        '两块法版', '十诫总纲', '十个后代', '十个「后代」', '宗主条约', '赫人条约', '历史序言',
        '两次数点', '两代人', '三个地点', '四大事件', '四位族长', '七大节期', '安息年', '禧年',
        '示玛', '五卷', '五祭', '十诫', '十灾', '三约', '第一', '第二', '第三', '第四', '第五',
        '第六', '首先', '其次', '最后', '一方面', '另一方面', '总纲', '序言', '条文', '赏罚',
        '见证', '结构', '主线', '脉络', '核心', '要点'
    ]] +
    # 4. mk-warn: 对照警诫（堕落、悖逆、拜偶像、旷野倒毙、异教对照、神学纠偏）
    [(w, 'mk-warn') for w in [
        '区别于近东异教', '近东异教', '偶像崇拜', '拜偶像', '金牛犊', '倒毙旷野', '法老硬心',
        '旷野试炼', '悖逆受咒', '律法主义', '反律主义', '罗马天主教', '亚米念', '伯拉纠',
        '自由主义', '底本假说', '绝不能', '决不能', '断乎不可', '并非', '不可', '堕落', '悖逆',
        '试探', '不信', '咒诅', '刑罚', '背约', '原罪', '败坏', '审判', '洪水', '巴别塔',
        '所多玛', '埋怨', '发怨言', '异教', '定罪', '虚妄', '假神', '罪恶', '死亡'
    ]] +
    # 5. mk-grat: 感恩回应（敬拜、顺服、爱神爱人、感恩、纪念、圣洁生活、传给后代）
    [(w, 'mk-grat') for w in [
        '甘心乐意', '诚心感恩', '爱神爱人', '传给后代', '教导儿女', '圣洁生活', '遵行十诫',
        '遵行律法', '顺服蒙福', '守安息日', '献上自己', '荣神益人', '爱神', '爱邻舍', '好行为',
        '事奉神', '敬拜', '顺服', '感恩', '纪念', '悔改', '祷告', '谦卑', '听从', '效法', '信靠'
    ]] +
    # 6. mk-logic: 逻辑连接词（因果、转折、递进、条件、总结）
    [(w, 'mk-logic') for w in [
        '归根结底', '由此可见', '换言之', '也就是说', '就是说', '之所以', '不仅', '而且', '非但',
        '反而', '并且', '因此', '所以', '故此', '然而', '但是', '可是', '不过', '因为', '既然',
        '唯独', '惟独', '借着', '藉着', '以致', '免得', '正如', '照样', '虽然', '于是', '从而',
        '而是', '乃是', '可见', '必须', '应当', '却'
    ]]
)

# Deduplicate keeping highest-priority category, sort longest-first for greedy matching
_SEM_MAP = {}
for _w, _c in SEM_TERMS:
    _SEM_MAP.setdefault(_w, _c)

_PATTERN = re.compile('|'.join(re.escape(w) for w in sorted(_SEM_MAP.keys(), key=len, reverse=True)))

# Strict word-boundary guard rules to eliminate false-positive compound splits
def _is_false_boundary(w, data, start, end):
    prev = data[start - 1] if start > 0 else ''
    nxt = data[end] if end < len(data) else ''
    if w == '中保':
        # Guard: 审判中保存 / 暗中保护 / 其中保留 / 中保守 / 空中保...
        if nxt in '存护留守全证':
            return True
        if prev in '判暗其空手狱':
            return True
    elif w == '却':
        if start == 0 or end == len(data):
            return True
        if prev in '忘推退却冷' or nxt in '步病除':
            return True
    elif w == '约':
        if prev in '大隐相' or nxt in '主瑟旦书伯翰珥拿0123456789一二三四五六七八九十':
            return True
    elif w == '见证':
        if prev == '作' and nxt == '人':
            return False
    elif w == '不可':
        # Avoid matching inside 不可或缺 / 不可分割 when it's just a neutral idiom if needed; keep theological 不可
        if nxt in '分或缺思':
            return True
    elif w == '实体':
        if nxt in '化店':
            return True
    elif w == '核心':
        if prev == '非':
            return True
    return False

# Per-block budget to keep marking refined, balanced, and scannable
BLOCK_BUDGET = {
    'mk-core': 3,
    'mk-cov': 3,
    'mk-struct': 2,
    'mk-warn': 2,
    'mk-grat': 2,
    'mk-logic': 3,
}

# Tags whose entire subtree must NEVER be semantically marked
# Note: 'aside' is NOT skipped globally because <aside class="call"> inside <main> is study prose;
# <aside class="toc" id="toc"> is outside <main> and also skipped via SKIP_CLASSES/SKIP_IDS.
SKIP_TAGS = {
    'head', 'title', 'script', 'style', 'svg', 'header', 'nav', 'footer',
    'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'a', 'button', 'summary', 'code', 'pre',
    'mark', 'option', 'select', 'textarea', 'input', 'figcaption', 'label', 'kbd',
    'noscript', 'template'
}

# Classes or IDs whose entire subtree must NEVER be marked (verbatim CCI quotes, bottom notes, modals, icon maps)
SKIP_CLASSES = {
    'cq', 'creedbox', 'creed', 'cl', 'ca', 'qi', 'vr', 'mmap', 'mmap-grid',
    'notes-box', 'nleg', 'svg-lb', 'srch-modal', 'phead', 'crumb', 'pager',
    'fab', 'toc', 'top', 'rbar', 'fl', 'meta', 'yr', 'ref', 'chip', 'chips',
    'ch-no', 'ch-top', 'disc-tag', 'gloss-bar', 'vidgrid', 'maptabs', 'mapblock',
    'chd'
}
SKIP_IDS = {'p-notes', 'notes', 'svg-lb', 'srch-modal', 'toc', 'fab', 'tpop'}

BLOCK_RESET_TAGS = {'p', 'li', 'td', 'dd', 'div', 'section', 'article', 'blockquote'}
VOID_TAGS = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'param', 'source', 'track', 'wbr'}


class _Annotator(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=False)
        self.out = []
        self.stack = []
        self.skip_depth = 0
        self.in_main = False
        self.counts = {k: 0 for k in BLOCK_BUDGET}
        self.blk_cnt = {k: 0 for k in BLOCK_BUDGET}
        self.blk_used = set()

    def _reset_block(self):
        self.blk_cnt = {k: 0 for k in BLOCK_BUDGET}
        self.blk_used = set()

    def _should_skip(self, tag, attrs_dict):
        if tag in SKIP_TAGS:
            return True
        el_id = attrs_dict.get('id', '')
        if el_id in SKIP_IDS:
            return True
        cls = attrs_dict.get('class', '')
        if cls:
            for c in cls.split():
                if c in SKIP_CLASSES:
                    return True
        return False

    def handle_starttag(self, tag, attrs):
        t = tag.lower()
        ad = {k.lower(): (v or '') for k, v in attrs}
        if t == 'main':
            self.in_main = True
        if t in BLOCK_RESET_TAGS:
            self._reset_block()
        raw = self.get_starttag_text()
        self.out.append(raw)
        if t in VOID_TAGS:
            return
        sk = self._should_skip(t, ad)
        if sk:
            self.skip_depth += 1
        self.stack.append((t, sk))

    def handle_startendtag(self, tag, attrs):
        self.out.append(self.get_starttag_text())

    def handle_endtag(self, tag):
        t = tag.lower()
        self.out.append(f'</{tag}>')
        if t == 'main':
            self.in_main = False
        if t in BLOCK_RESET_TAGS:
            self._reset_block()
        for i in range(len(self.stack) - 1, -1, -1):
            st_tag, st_sk = self.stack[i]
            if st_tag == t:
                for _, sk in self.stack[i:]:
                    if sk:
                        self.skip_depth = max(0, self.skip_depth - 1)
                del self.stack[i:]
                break

    def handle_data(self, data):
        if not self.in_main or self.skip_depth > 0 or len(data.strip()) < 2:
            self.out.append(data)
            return

        def _repl(m):
            w = m.group(0)
            cat = _SEM_MAP[w]
            if w in self.blk_used or self.blk_cnt[cat] >= BLOCK_BUDGET[cat]:
                return w
            if _is_false_boundary(w, data, m.start(), m.end()):
                return w
            self.blk_used.add(w)
            self.blk_cnt[cat] += 1
            self.counts[cat] += 1
            return f'<span class="mk {cat}">{w}</span>'

        self.out.append(_PATTERN.sub(_repl, data))

    def handle_entityref(self, name):
        self.out.append(f'&{name};')

    def handle_charref(self, name):
        self.out.append(f'&#{name};')

    def handle_comment(self, data):
        self.out.append(f'<!--{data}-->')

    def handle_decl(self, decl):
        self.out.append(f'<!{decl}>')

    def handle_pi(self, data):
        self.out.append(f'<?{data}>')


def annotate(html_str):
    p = _Annotator()
    p.feed(html_str)
    p.close()
    return ''.join(p.out), p.counts

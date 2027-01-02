# -*- coding: utf-8 -*-
"""v9.0.0 经文数据层：和合本修订版（RCUV 2010，简体）。
来源：信望爱站 bible.fhl.net JSON API（version=rcuv, gb=1），1189 章缓存在 /workspace/rcuv_raw。
- verses(ref)：给正文里的「钥节卡 / 填空」取纯文本。
- build_json(site, out_stats)：为全站所有引用到的书卷章节（含全部摩西五经 187 章及所有整章/多章/跨章引用）打包完整章节经文到 site/assets/data/rcuv/<BOOK>.json。"""
import json, os, re
import vref

RAW = os.environ.get("RCUV_RAW", "/workspace/rcuv_raw/")
T2S = str.maketrans({'裏':'里','羣':'群','鈎':'钩','窰':'窑','躭':'耽','峯':'峰','銹':'锈','徵':'征','稭':'秸','粃':'秕','摺':'折'})
FN = re.compile(r'\(\s*\[\s*(\d+)\.(\d+)(?:\s*[-–]\s*[\d.]+)?\s*\]\s*((?:[^()]|\([^()]*\))*)\)')
_CH = {}
FN2 = re.compile(r'\[\s*(\d+)\.(\d+)\s*\]\s*([^()\[\]]*)\)')

def _clean(t):
    t = re.sub(r'<br\s*/?>', '\n', t)
    t = re.sub(r'<u>(.*?)</u>', r'{\1}', t, flags=re.S)
    t = re.sub(r'<[^>]+>', '', t)
    t = re.sub(r'[ \t\u3000]+', '', t)
    t = re.sub(r'\n+', '\n', t).strip().translate(T2S)
    return t

def chapter(code, c):
    k = (code, c)
    if k in _CH: return _CH[k]
    f = f'{RAW}{code}.{c}.json'
    d = {}; meta = {}; S = []
    if os.path.exists(f):
        for r in json.load(open(f, encoding='utf-8'))['record']:
            t = r['bible_text']; sec = int(r['sec'])
            heads = [re.sub(r'<[^>]+>|\s+', '', h).translate(T2S) for h in re.findall(r'<h2>(.*?)</h2>', t, flags=re.S)]
            par = [p.strip() for p in re.findall(r'（#([^）|]*)\|?）', t)]
            t = re.sub(r'<h2>.*?</h2>', '', t, flags=re.S); t = re.sub(r'（#[^）]*）', '', t)
            meta[sec] = (heads, par); S.append(f'\x01{sec}\x02' + t)
        S = re.sub(r'\(v\s*\d+\(v\*\s*', '', ''.join(S))
        notes = {}
        def owner(pos):
            m = None
            for m in re.finditer(r'\x01(\d+)\x02', S[:pos]): pass
            return int(m.group(1)) if m else 0
        def rep(m):
            notes.setdefault(owner(m.start()), []).append(_clean(re.sub(r'\x01\d+\x02', '', m.group(3))))
            return ''.join(re.findall(r'\x01\d+\x02', m.group(0)))
        S = FN.sub(rep, S); S = FN2.sub(rep, S)
        for m in re.finditer(r'\x01(\d+)\x02([^\x01]*)', S):
            sec = int(m.group(1)); d[sec] = (_clean(m.group(2)), meta[sec][0], meta[sec][1], notes.get(sec, []))
    _CH[k] = d; return d

def plain(t): return t.replace('{', '').replace('}', '').replace('\n', '')

def verses(ref):
    """ref 形如 太5:3-12 / 约3:16 / 创12:1-3（单章）；返回去掉专名号与分行的纯文本。"""
    m = re.match(r'^(\D+?)\s*(\d+):(\d+)(?:-(\d+))?$', ref.strip())
    if not m: raise ValueError(ref)
    code = vref.NAME[m[1]]; c, v1, v2 = int(m[2]), int(m[3]), int(m[4] or m[3])
    ch = chapter(code, c)
    if not all(v in ch for v in range(v1, v2 + 1)): raise KeyError(ref)
    return ''.join(plain(ch[v][0]) for v in range(v1, v2 + 1))

PENTATEUCH = ('GEN', 'EXO', 'LEV', 'NUM', 'DEU')

def build_json(site, out_stats):
    # Collect every chapter needed across the entire site + all 187 chapters of the Pentateuch
    need_ch = {}
    for bk in PENTATEUCH:
        need_ch[bk] = set(vref.VC[bk].keys())
    for code, c1, v1, c2, v2 in vref.REFS:
        for c in range(c1, c2 + 1):
            if c in vref.VC.get(code, {}):
                need_ch.setdefault(code, set()).add(c)

    out = {}; miss = []; tot_ch = 0; tot_v = 0
    for b in vref.CODES:
        chs = sorted(need_ch.get(b, ()))
        if not chs: continue
        o = {'v': {}, 'n': {}, 'h': {}, 'm': {}}
        for c in chs:
            d = chapter(b, c)
            if not d:
                miss.append(f'{b}.{c}')
                continue
            tot_ch += 1
            sc = str(c)
            o['m'][sc] = max(d)
            o['v'][sc] = {}
            hs = []
            for v, (txt, heads, par, notes) in sorted(d.items()):
                o['v'][sc][str(v)] = txt
                tot_v += 1
                if notes:
                    o['n'].setdefault(sc, {})[str(v)] = notes
                for h in heads:
                    hs.append([v, h, ';'.join(par)])
            if hs:
                o['h'][sc] = hs
        if not o['n']: del o['n']
        if not o['h']: del o['h']
        if o['v']: out[b] = o

    D = os.path.join(site, 'assets', 'data', 'rcuv'); os.makedirs(D, exist_ok=True)
    for f in os.listdir(D): os.remove(os.path.join(D, f))
    sz = 0
    for b, o in out.items():
        s = json.dumps(o, ensure_ascii=False, separators=(',', ':'))
        open(os.path.join(D, b + '.json'), 'w', encoding='utf-8').write(s)
        sz += len(s.encode())

    st = {
        'refs': vref.STATS['refs'],
        'unique_refs': len(vref.REFS),
        'chapters': tot_ch,
        'verses': tot_v,
        'books': len(out),
        'missing': miss,
        'kb': sz // 1024,
    }
    json.dump(st, open(out_stats, 'w'), ensure_ascii=False, indent=0)
    print(f"RCUV v9: {st['refs']} refs ({st['unique_refs']} unique) · {tot_ch} full chapters · {tot_v} verses · {len(out)} books · {sz//1024} KB · missing {len(miss)}")
    return st

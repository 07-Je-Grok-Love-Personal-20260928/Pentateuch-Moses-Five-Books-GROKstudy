import semmark
# -*- coding: utf-8 -*-
import os,re,json,importlib,sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import lib,tpl,vref,rcuv
from bible import verses
OUT='../site'

# copy static assets (css/js/vendor) — never copy a CNAME
import shutil
ST=os.path.join(os.path.dirname(os.path.abspath(__file__)),'static')
A=os.path.join(OUT,'assets')
os.makedirs(A,exist_ok=True)
for fn in ('site.css','site.js','verse.js','mmap.css','mmap.js'):
    shutil.copy2(os.path.join(ST,fn), os.path.join(A,fn))
vend_src=os.path.join(ST,'vendor')
vend_dst=os.path.join(A,'vendor')
if os.path.isdir(vend_src):
    if os.path.isdir(vend_dst): shutil.rmtree(vend_dst)
    shutil.copytree(vend_src,vend_dst)
# prevent accidental CNAME in site/
cn=os.path.join(OUT,'CNAME')
if os.path.exists(cn): os.remove(cn)
MODS={'index.html':'p_index','genesis.html':'p_genesis','exodus.html':'p_exodus','leviticus.html':'p_leviticus','numbers.html':'p_numbers','deuteronomy.html':'p_deuteronomy','covenant.html':'p_covenant','atlas.html':'p_atlas','creeds.html':'p_creeds','confessions.html':'p_confessions','memory.html':'p_memory','sources.html':'p_sources'}
warn=[]
def norm(s): return re.sub(r'[\s，。；：、！？「」『』“”‘’―…—,.;:!?()（）《》·]','',s)
DEF={'genesis.html':'创','exodus.html':'出','leviticus.html':'利','numbers.html':'民','deuteronomy.html':'申'}
BK='(?:创|出|利|民|申|书|士|王上|王下|诗|赛|耶|何|太|可|路|约壹|约|徒|罗|林前|林后|加|弗|西|来|彼前|彼后|启|雅)'
def lint(fn,html):
    txt=re.sub(r'<[^>]+>','',html)
    for m in re.finditer(r'「([^「」]{4,160})」[^「」（]{0,3}（('+BK+r'?)(\d+:\d+(?:[-–]\d+)?)[^）]*）',txt):
        bk=m[2] or DEF.get(fn)
        if not bk: continue
        q,ref=m[1],bk+m[3].replace('–','-')
        try: v=verses(ref)
        except Exception as e: warn.append((fn,ref,q,'ERR '+str(e)));continue
        vv=norm(re.sub(r'（[^）]*）','',v)); parts=[norm(p) for p in re.split(r'……|…',q) if norm(p)]
        pos=0;ok=True
        for p in parts:
            i=vv.find(p,pos)
            if i<0: ok=False;break
            pos=i+len(p)
        if not ok: warn.append((fn,ref,q,v[:90]))
PAGE_IDX={f:i+1 for i,(f,_,_) in enumerate(tpl.PAGES)}
SEARCH_IDX=[]
def _strip(s): return re.sub(r'\s+',' ',re.sub(r'<[^>]+>','',s)).strip()
def _index_page(fn, ptitle, html):
    SEARCH_IDX.append(dict(u=fn, p=ptitle, k='页面', t=ptitle, s=''))
    for m in re.finditer(r'<section class="(?:part|sec)" id="([^"]+)">\s*<h[23][^>]*data-t="([^"]+)"', html):
        SEARCH_IDX.append(dict(u=f'{fn}#{m[1]}', p=ptitle, k='小节', t=m[2], s=''))
    for m in re.finditer(r'<article class="ch-card" id="(ch-\d+)"[^>]*>(.*?)</article>', html, re.S):
        no = re.search(r'<span class="ch-no">([^<]+)</span>', m[2])
        tt = re.search(r'<span class="ch-tt">([^<]+)</span>', m[2])
        ps = re.findall(r'<p[^>]*>(.*?)</p>', m[2], re.S)
        ex = _strip(' '.join(ps))[:130]
        SEARCH_IDX.append(dict(u=f'{fn}#{m[1]}', p=ptitle, k='逐章导读', t=(no[1]+' ' if no else '')+(tt[1] if tt else m[1]), s=ex))
    for m in re.finditer(r'<div class="gloss-card" id="(term-[^"]+)"[^>]*>(.*?)</div>\s*(?=<div class="gloss-card"|</div>)', html, re.S):
        b = re.search(r'<b>([^<]+)</b>', m[2])
        tr = re.search(r'<span class="tr">([^<]+)</span>', m[2])
        ex = _strip(m[2])[:130]
        tid=m[1].replace('term-',''); SEARCH_IDX.append(dict(u=f'{fn}#{m[1]}', p=ptitle, k='术语', t=(b[1] if b else m[1])+(' ('+tr[1]+')' if tr else '')+(' ['+tid+']' if tid not in (tr[1].lower() if tr else '') else ''), s=ex))
    for m in re.finditer(r'<div class="disc-card [^"]*"[^>]*>.*?<p class="disc-q">([^<]+)</p>', html, re.S):
        SEARCH_IDX.append(dict(u=f'{fn}#discuss', p=ptitle, k='讨论题', t=_strip(m[1])[:70], s='罪—救赎—感恩讨论题'))
for fn,mod in MODS.items():
    lib.reset_outline(PAGE_IDX.get(fn, 0))
    m=importlib.import_module(mod)
    body=m.build_body() if hasattr(m,'build_body') else m.BODY
    page_bk={'genesis.html':'GEN','exodus.html':'EXO','leviticus.html':'LEV','numbers.html':'NUM','deuteronomy.html':'DEU'}.get(fn)
    h=tpl.page(fn,m.TITLE,m.DESC,m.HERO,body,bk=page_bk)
    h=vref.wrap(h)
    h,m_cnt=semmark.annotate(h)
    lint(fn,h)
    _index_page(fn, m.TITLE, h)
    open(f'{OUT}/{fn}','w',encoding='utf-8').write(h)
    print(fn,len(h),'marks',sum(m_cnt.values()))
os.makedirs(f'{OUT}/assets/data', exist_ok=True)
json.dump(SEARCH_IDX, open(f'{OUT}/assets/data/search.json','w',encoding='utf-8'), ensure_ascii=False, separators=(',',':'))
print('SEARCH_IDX', len(SEARCH_IDX))
json.dump(lib.USED,open('used.json','w'),ensure_ascii=False,indent=0)
print('USED',len(lib.USED)); print('LINT',len(warn))
print('VREF',vref.STATS.get('refs'),'unique',len(vref.REFS))
st=rcuv.build_json(OUT,'rcuv_stats.json')
print('RCUV missing',len(st.get('missing') or []))
for w in warn: print(' ',w)

# v8: Automated build-time template/code-leak & duplicate SVG ID gate across ALL 12 HTML files
_LEAK_RE = re.compile(r'\{hh\(|\{esc\(|\{callout\(|\{md\(|\bundefined\b|\bNaN\b')
_leaks = []
_dup_svg_ids = []
for _fn in MODS:
    _raw = open(f'{OUT}/{_fn}', encoding='utf-8').read()
    # Strip <script> and <style> before checking prose/markup for undefined/NaN leaks
    _noscr = re.sub(r'(?is)<(script|style)[^>]*>.*?</\1>', '', _raw)
    _m = _LEAK_RE.search(_noscr)
    if _m:
        _leaks.append((_fn, _m.group(0)))
    _svg_ids = re.findall(r'<svg[^>]*>.*?</svg>', _raw, re.S)
    _seen = set()
    for _sb in _svg_ids:
        for _id in re.findall(r'\bid="([^"]+)"', _sb):
            if _id in _seen:
                _dup_svg_ids.append((_fn, _id))
            _seen.add(_id)
if _leaks:
    raise SystemExit(f'FATAL: template/code leak detected: {_leaks[:5]}')
if _dup_svg_ids:
    raise SystemExit(f'FATAL: duplicate SVG ID detected: {_dup_svg_ids[:5]}')
print('v8 GATE PASS: 0 code leaks, 0 duplicate SVG IDs across', len(MODS), 'HTML files')

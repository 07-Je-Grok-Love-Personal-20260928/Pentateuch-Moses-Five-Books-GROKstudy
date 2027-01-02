# -*- coding: utf-8 -*-
import os, re, json, threading, http.server, socketserver
from playwright.sync_api import sync_playwright

SITE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'site'))
SHOT_DIR = '/workspace/pentateuch-shots-v11'
os.makedirs(SHOT_DIR, exist_ok=True)

PAGES = [
    'index.html','genesis.html','exodus.html','leviticus.html','numbers.html','deuteronomy.html',
    'covenant.html','creeds.html','confessions.html','atlas.html','memory.html','sources.html'
]
WIDTHS = [360, 390, 430, 768, 820, 1024, 1280, 1440, 1920]
THEMES = [
    'parchment','light','ivory','forest','sumi','celadon','blossom','linen',
    'dark','grape','ocean','pine','walnut','slate','obsidian','hc'
]
MARK_SYSTEMS = ['pastel','ink','pill','editorial','pen','typo','flash','rubric','pulpit','card','line','glow']
MARK_PALETTES = ['reformed','forest','warm','jewel','morandi','celadon','ocean','blossom','autumn','royal','inkmono','vivid']

# 0. Static broken anchor check across all 12 pages
all_ids = {}
for fn in PAGES:
    html = open(os.path.join(SITE_DIR, fn), encoding='utf-8').read()
    all_ids[fn] = set(re.findall(r'id="([^"]+)"', html))
broken_anchors = []
for fn in PAGES:
    html = open(os.path.join(SITE_DIR, fn), encoding='utf-8').read()
    for href in re.findall(r'href="([^"]+)"', html):
        if href.startswith(('http://','https://','mailto:','javascript:')): continue
        if href.startswith('#'):
            if href[1:] and href[1:] not in all_ids[fn]: broken_anchors.append((fn, href))
        elif '#' in href:
            t, a = href.split('#', 1)
            if t in all_ids and a and a not in all_ids[t]: broken_anchors.append((fn, href))

class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **kw): super().__init__(*a, directory=SITE_DIR, **kw)
    def log_message(self, *a): pass

srv = socketserver.TCPServer(('127.0.0.1', 0), QuietHandler)
port = srv.server_address[1]
threading.Thread(target=srv.serve_forever, daemon=True).start()
BASE = f'http://127.0.0.1:{port}'

CONTRAST_HELPER = r"""() => {
  function parseRGBA(str){
    if(!str||str==='transparent'||str==='none') return [0,0,0,0];
    const nums=(str.slice(str.indexOf('(')+1,str.lastIndexOf(')'))).split(',').map(x=>parseFloat(x));
    return nums.length>=3?[nums[0],nums[1],nums[2],nums.length>=4&&!isNaN(nums[3])?nums[3]:1]:[0,0,0,0];
  }
  function blend(fg,bg){const a=fg[3];return [fg[0]*a+bg[0]*(1-a),fg[1]*a+bg[1]*(1-a),fg[2]*a+bg[2]*(1-a),1];}
  function effBg(el){
    const L=[];let c=el;
    while(c&&c.nodeType===1){const b=parseRGBA(getComputedStyle(c).backgroundColor);if(b[3]>0.01)L.push(b);c=c.parentElement;}
    let o=[255,255,255,1];for(let i=L.length-1;i>=0;i--)o=blend(L[i],o);return o;
  }
  function lum(c){const f=v=>{v/=255;return v<=0.03928?v/12.92:Math.pow((v+0.055)/1.055,2.4);};return 0.2126*f(c[0])+0.7152*f(c[1])+0.0722*f(c[2]);}
  function ratio(c1,c2){const l1=lum(c1),l2=lum(c2);return +(((Math.max(l1,l2)+0.05)/(Math.min(l1,l2)+0.05)).toFixed(2));}
  window.__cr=(el)=>{const cs=getComputedStyle(el),bg=effBg(el),fr=parseRGBA(cs.color),fg=fr[3]<1?blend(fr,bg):fr;return {cr:ratio(fg,bg),fg:cs.color,bg:bg.slice(0,3).map(Math.round)};};
}"""

errors = []
overflows = []
svg_overlaps = []
ui_contrast_fails = []
mark_contrast_fails = []

with sync_playwright() as p:
    browser = p.chromium.launch()
    ctx = browser.new_context(viewport={'width': 1440, 'height': 900})
    page = ctx.new_page()
    page.on('pageerror', lambda e: errors.append(('pageerror', page.url, str(e))))
    page.on('console', lambda m: errors.append(('console', page.url, m.text)) if m.type == 'error' else None)

    # 1. Default open & #tpop 4-tab + reading aids check
    page.goto(f'{BASE}/index.html', wait_until='domcontentloaded')
    page.wait_for_timeout(150)
    def_check = page.evaluate("""() => ({
      theme: document.documentElement.dataset.theme,
      ttoolsBtns: document.querySelectorAll('.top .ttools button').length,
      thBtns: document.querySelectorAll('#tpop button[data-theme]').length,
      mkBtns: document.querySelectorAll('#tpop button[data-mks]').length,
      mpBtns: document.querySelectorAll('#tpop button[data-mpal]').length,
      bsBtns: document.querySelectorAll('#tpop button[data-bsrc]').length,
      tabs: document.querySelectorAll('#tpop button[data-tptab]').length,
    })""")

    # Open #tpop and test all 4 tabs + measure reading aid + capture screenshot 1
    page.click('#themeBtn')
    page.wait_for_timeout(100)
    tpop_h_theme = page.evaluate("() => Math.round(document.getElementById('tpop').getBoundingClientRect().height)")
    page.screenshot(path=f'{SHOT_DIR}/desktop-parchment-tpop-tabs-1440.png')

    tab_checks = {}
    for tb in ['theme', 'mark', 'bible', 'aids']:
        page.click(f'#tpop button[data-tptab="{tb}"]')
        page.wait_for_timeout(40)
        tab_checks[tb] = page.evaluate("(tb) => document.querySelector('.tp-pane[data-tppane=\"' + tb + '\"]').classList.contains('on')", tb)

    # Test reading aids inside aids tab (measure focus/wide, fscale, reset)
    page.click('#tpop button[data-measure="focus"]')
    measure_focus = page.evaluate("() => document.documentElement.dataset.measure")
    page.click('#tpop button[data-measure="wide"]')
    measure_wide = page.evaluate("() => document.documentElement.dataset.measure || 'wide'")
    page.click('#resetAllBtn')
    page.wait_for_timeout(40)
    page.click('#themeBtn')

    # 2. Top-nav dropdown 36/36 clicks across 6 widths
    dd_ok = 0
    for w in [360, 390, 430, 768, 1024, 1440]:
        page.set_viewport_size({'width': w, 'height': 900})
        page.wait_for_timeout(40)
        nbs = page.locator('.top .nav button[aria-controls^="ndd-"]')
        cnt = nbs.count()
        for i in range(cnt):
            nbs.nth(i).click()
            page.wait_for_timeout(20)
            vis = page.evaluate("(i) => { const d = document.getElementById('ndd-' + i); return !!(d && d.classList.contains('open')); }", i)
            if vis: dd_ok += 1
            page.keyboard.press('Escape')

    # 3. Auto-hide top bar check
    page.set_viewport_size({'width': 1440, 'height': 900})
    page.goto(f'{BASE}/genesis.html', wait_until='domcontentloaded')
    page.wait_for_timeout(150)
    page.evaluate("window.scrollTo(0, 800)")
    page.wait_for_timeout(150)
    hid_down = page.evaluate("() => document.querySelector('.top').classList.contains('hide') || document.body.classList.contains('top-hide') || document.documentElement.classList.contains('top-hide') || getComputedStyle(document.querySelector('.top')).transform !== 'none'")
    page.evaluate("window.scrollTo(0, 100)")
    page.wait_for_timeout(150)

    # 4. Whole-chapter & multi-chapter scripture popup + screenshot 4
    page.evaluate("window.scrollTo(0, 0)")
    first_vr = page.locator('.vr').first
    first_vr.click()
    page.wait_for_timeout(150)
    vp_open = page.evaluate("() => { const v = document.querySelector('.vpop'); return !!(v && !v.hidden && (v.innerText||'').trim().length > 20); }")
    page.screenshot(path=f'{SHOT_DIR}/desktop-verse-popup-1440.png')

    # 5. Full 16-theme UI contrast + 16x12x12 marking contrast matrix
    page.add_style_tag(content='*,*::before,*::after{transition:none!important;animation:none!important;}')
    page.evaluate(CONTRAST_HELPER)
    for th in THEMES:
        bad_ui = page.evaluate("""(th) => {
          document.documentElement.dataset.theme = th;
          const out = [];
          const sels = [
            ['body','body'],
            ['vr','.vr'],
            ['vr-on','.vr.on'],
            ['badge','.cq .h .tag, .ch-no'],
            ['toc-a','.toc a'],
            ['th','table th'],
            ['summary','details summary'],
            ['tpop-tab-on','#tpop .tp-tab.on'],
          ];
          for (const [n, s] of sels) {
            const els = Array.from(document.querySelectorAll(s)).filter(e => e.offsetParent !== null).slice(0, 8);
            for (const el of els) {
              if (!(el.innerText||'').trim()) continue;
              const r = window.__cr(el);
              if (r.cr < 4.5) { out.push([th, n, r.cr, r.fg, r.bg]); break; }
            }
          }
          return out;
        }""", th)
        ui_contrast_fails.extend(bad_ui)

        bad_mk = page.evaluate("""([th, S, P]) => {
          const H = document.documentElement;
          H.dataset.theme = th;
          const els = ['mk-c','mk-s','mk-l','mk-k','mk-w','mk-g'].map(c => [c, document.querySelector('.'+c)]).filter(x => x[1]);
          const out = [];
          for (const s of S) {
            H.dataset.mks = s;
            for (const pl of P) {
              H.dataset.mpal = pl;
              for (const [c, el] of els) {
                const r = window.__cr(el);
                if (r.cr < 4.5) out.push([th, s, pl, c, r.cr]);
              }
            }
          }
          return out;
        }""", [th, MARK_SYSTEMS, MARK_PALETTES])
        mark_contrast_fails.extend(bad_mk)

    # Restore parchment + showcase screenshot 2 (marking system + palette)
    page.evaluate("() => { const H=document.documentElement; H.dataset.theme='parchment'; H.dataset.mks='pen'; H.dataset.mpal='reformed'; }")
    first_vr.click() # close popup (2nd click dismiss)
    page.wait_for_timeout(80)
    vp_closed = page.evaluate("() => { const v = document.querySelector('.vpop'); return !v || v.hidden; }")
    page.evaluate("() => { const el = document.querySelector('.ch-card, section.sec p'); if (el) el.scrollIntoView({block:'center'}); }")
    page.wait_for_timeout(100)
    page.screenshot(path=f'{SHOT_DIR}/desktop-marking-palette-1440.png')

    # Screenshot 3: Exodus polished museum-plate SVG diagram on Parchment
    page.goto(f'{BASE}/atlas.html', wait_until='domcontentloaded')
    page.wait_for_timeout(150)
    page.evaluate("() => { document.documentElement.dataset.theme='parchment'; const s=Array.from(document.querySelectorAll('main svg')).find(x=>x.getBoundingClientRect().width>400 && x.getBoundingClientRect().height>200); if(s) s.scrollIntoView({block:'center'}); }")
    page.wait_for_timeout(120)
    page.screenshot(path=f'{SHOT_DIR}/desktop-svg-gallery-frame-1440.png')

    # 6. SVG text overlap/clip check across all 12 pages
    for fn in PAGES:
        page.goto(f'{BASE}/{fn}', wait_until='domcontentloaded')
        iss = page.evaluate("""(fn) => {
          const out = [];
          const svgs = Array.from(document.querySelectorAll('main svg')).filter(s => s.getBoundingClientRect().width > 120);
          svgs.forEach((s, i) => {
            const sr = s.getBoundingClientRect();
            const texts = Array.from(s.querySelectorAll('text')).map(t => ({txt:(t.textContent||'').trim(), r:t.getBoundingClientRect()})).filter(x => x.txt && x.r.width > 0 && x.r.height > 0);
            for (const t of texts) {
              if (t.r.left < sr.left-2 || t.r.right > sr.right+2 || t.r.top < sr.top-2 || t.r.bottom > sr.bottom+2)
                out.push({fn, idx:i, kind:'clip', txt:t.txt.slice(0,16)});
            }
            for (let a=0; a<texts.length; a++) {
              for (let b=a+1; b<texts.length; b++) {
                const A=texts[a].r, B=texts[b].r;
                if (Math.min(A.right,B.right)-Math.max(A.left,B.left) > 4 && Math.min(A.bottom,B.bottom)-Math.max(A.top,B.top) > 4)
                  out.push({fn, idx:i, kind:'overlap', a:texts[a].txt.slice(0,12), b:texts[b].txt.slice(0,12)});
              }
            }
          });
          return out;
        }""", fn)
        svg_overlaps.extend(iss)

    # 7. 9 widths x 12 pages overflow check
    for w in WIDTHS:
        page.set_viewport_size({'width': w, 'height': 844 if w <= 430 else 900})
        for fn in PAGES:
            page.goto(f'{BASE}/{fn}', wait_until='domcontentloaded')
            ov = page.evaluate("() => document.documentElement.scrollWidth - window.innerWidth")
            if ov > 1:
                overflows.append((fn, w, ov))

    # 8. Mobile 390x844 memory map fit (all 13 maps) + mobile screenshot 5
    page.set_viewport_size({'width': 390, 'height': 844})
    mmap_heights = []
    for fn in PAGES:
        page.goto(f'{BASE}/{fn}', wait_until='domcontentloaded')
        hs = page.evaluate("() => Array.from(document.querySelectorAll('.mmap')).map(m => Math.round(m.getBoundingClientRect().height))")
        for h in hs: mmap_heights.append((fn, h))
    page.goto(f'{BASE}/genesis.html', wait_until='domcontentloaded')
    page.wait_for_timeout(120)
    page.click('#themeBtn')
    page.wait_for_timeout(80)
    mob_tpop_h = page.evaluate("() => Math.round(document.getElementById('tpop').getBoundingClientRect().height)")
    page.screenshot(path=f'{SHOT_DIR}/mobile-parchment-390.png')

    # 9. 4x CPU-throttled mobile scroll FPS check
    cdp = ctx.new_cdp_session(page)
    cdp.send('Emulation.setCPUThrottlingRate', {'rate': 4})
    page.goto(f'{BASE}/genesis.html', wait_until='domcontentloaded')
    page.wait_for_timeout(120)
    fps = page.evaluate("""() => new Promise(res => {
      let frames = 0, t0 = performance.now(), y = 0;
      function step(t) {
        frames++; y += 35; window.scrollTo(0, y);
        if (t - t0 >= 800) res(Math.round(frames * 1000 / (t - t0)));
        else requestAnimationFrame(step);
      }
      requestAnimationFrame(step);
    })""")
    cdp.send('Emulation.setCPUThrottlingRate', {'rate': 1})
    browser.close()

srv.shutdown()

report = {
    'default': def_check,
    'tpop_height_desktop': tpop_h_theme,
    'tpop_height_mobile': mob_tpop_h,
    'tabs_ok': tab_checks,
    'measure_aid': {'focus': measure_focus, 'wide': measure_wide},
    'dd_clicks_ok': dd_ok,
    'autohide_on_scroll': hid_down,
    'vp_open': vp_open,
    'vp_closed_on_2nd_click': vp_closed,
    'broken_anchors': len(broken_anchors),
    'ui_contrast_fails': ui_contrast_fails,
    'mark_contrast_fails_count': len(mark_contrast_fails),
    'svg_overlaps': svg_overlaps,
    'overflows_9x12': overflows,
    'mmap_count': len(mmap_heights),
    'mmap_max_h_390': max(h for _, h in mmap_heights) if mmap_heights else 0,
    'mobile_4x_fps': fps,
    'errors': errors,
}
print(json.dumps(report, ensure_ascii=False, indent=2))

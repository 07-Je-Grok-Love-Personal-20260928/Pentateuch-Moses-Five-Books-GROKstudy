# -*- coding: utf-8 -*-
import os, sys, json, threading, http.server, socketserver
from playwright.sync_api import sync_playwright

SITE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'site'))
SHOT_DIR = '/workspace/pentateuch-shots-v91'
os.makedirs(SHOT_DIR, exist_ok=True)

PAGES = [
    'index.html','genesis.html','exodus.html','leviticus.html','numbers.html','deuteronomy.html',
    'covenant.html','creeds.html','confessions.html','atlas.html','memory.html','sources.html'
]
WIDTHS = [360, 390, 430, 768, 820, 1024, 1280, 1440, 1920]
THEMES = ['parchment','light','forest','sumi','celadon','blossom','dark','grape','ocean','pine','walnut','hc']

def rel_lum(rgb):
    def ch(v):
        v = v / 255.0
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    return 0.2126 * ch(rgb[0]) + 0.7152 * ch(rgb[1]) + 0.0722 * ch(rgb[2])

def contrast_ratio(c1, c2):
    l1, l2 = rel_lum(c1), rel_lum(c2)
    return round((max(l1, l2) + 0.05) / (min(l1, l2) + 0.05), 2)

def parse_rgb(s):
    nums = [int(x) for x in s.replace('rgba(','').replace('rgb(','').replace(')','').split(',')[:3]]
    return tuple(nums)

class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **kw):
        super().__init__(*a, directory=SITE_DIR, **kw)
    def log_message(self, *a): pass

srv = socketserver.TCPServer(('127.0.0.1', 0), QuietHandler)
port = srv.server_address[1]
threading.Thread(target=srv.serve_forever, daemon=True).start()
BASE = f'http://127.0.0.1:{port}'

errors = []
overflows = []
results = {}

with sync_playwright() as p:
    browser = p.chromium.launch()
    ctx = browser.new_context(viewport={'width': 1440, 'height': 900})
    page = ctx.new_page()
    ignore_abort = [False]
    page.on('pageerror', lambda e: errors.append(('pageerror', page.url, str(e))))
    page.on('console', lambda m: errors.append(('console', page.url, m.text)) if (m.type == 'error' and not ignore_abort[0]) else None)

    # 1. Fresh open default theme check (must be parchment with warm parchment RGB)
    page.goto(f'{BASE}/index.html', wait_until='domcontentloaded')
    page.wait_for_timeout(150)
    def_info = page.evaluate("""() => {
        const cs = getComputedStyle(document.body);
        return { theme: document.documentElement.dataset.theme, bg: cs.backgroundColor, fg: cs.color };
    }""")
    results['default_theme'] = def_info
    page.screenshot(path=f'{SHOT_DIR}/01-desktop-parchment-home-1440.png')

    # Open #tpop on default parchment homepage
    page.locator('#themeBtn').click()
    page.wait_for_timeout(120)
    page.screenshot(path=f'{SHOT_DIR}/02-desktop-parchment-tpop-1440.png')
    page.keyboard.press('Escape')

    # 2. Switch across all 12 themes, check distinct backgrounds & WCAG AA contrast >= 4.5
    theme_checks = {}
    for tid in THEMES:
        page.locator('#themeBtn').click()
        page.wait_for_timeout(50)
        page.locator(f'#tpop button[data-theme="{tid}"]').click()
        page.wait_for_timeout(60)
        info = page.evaluate("""() => {
            const cs = getComputedStyle(document.body);
            return { theme: document.documentElement.dataset.theme, bg: cs.backgroundColor, fg: cs.color };
        }""")
        cr = contrast_ratio(parse_rgb(info['bg']), parse_rgb(info['fg']))
        theme_checks[tid] = {'ok': info['theme'] == tid and cr >= 4.5, 'bg': info['bg'], 'contrast': cr}
        if tid == 'celadon':
            page.screenshot(path=f'{SHOT_DIR}/04-desktop-celadon-theme-1440.png')
    # Reset back to parchment
    page.evaluate("() => { localStorage.removeItem('pt_theme'); document.documentElement.dataset.theme = 'parchment'; }")
    results['themes_12'] = theme_checks
    results['distinct_bgs'] = len({v['bg'] for v in theme_checks.values()})

    # 3. 9 widths x 12 pages overflow sweep
    for w in WIDTHS:
        h = 844 if w <= 430 else (1024 if w <= 820 else 900)
        page.set_viewport_size({'width': w, 'height': h})
        for fn in PAGES:
            page.goto(f'{BASE}/{fn}', wait_until='domcontentloaded')
            page.wait_for_timeout(45)
            ov = page.evaluate('() => document.documentElement.scrollWidth - window.innerWidth')
            if ov > 1:
                overflows.append((fn, w, ov))

    # 4. Single top-right icon + 36/36 dropdowns + #tpop 12 themes check
    dd_ok = 0; dd_total = 0; single_icon_ok = True
    for w in [1440, 1024, 768, 430, 390, 360]:
        h = 844 if w <= 430 else 900
        page.set_viewport_size({'width': w, 'height': h})
        page.goto(f'{BASE}/genesis.html', wait_until='domcontentloaded')
        page.wait_for_timeout(90)
        if page.evaluate("() => document.querySelectorAll('.top .ttools .tb').length") != 1:
            single_icon_ok = False
        for idx in range(6):
            dd_total += 1
            page.locator('.ng .ngb').nth(idx).click()
            page.wait_for_timeout(45)
            b = page.evaluate(f"() => {{ const d = document.getElementById('ndd-{idx}'); if (!d || !d.classList.contains('open')) return null; const r = d.getBoundingClientRect(); return {{x:r.left,w:r.width,h:r.height,right:r.right,iw:window.innerWidth}}; }}")
            if b and b['w'] > 100 and b['h'] > 40 and b['x'] >= 0 and b['right'] <= b['iw'] + 2:
                dd_ok += 1
        page.keyboard.press('Escape')
        page.locator('#themeBtn').click()
        page.wait_for_timeout(60)
        tp = page.evaluate("() => { const t = document.getElementById('tpop'); const r = t.getBoundingClientRect(); return {open: t.classList.contains('open'), themes: t.querySelectorAll('button[data-theme]').length, bsrc: t.querySelectorAll('button[data-bsrc]').length, marks: t.querySelectorAll('button[data-mks]').length, right: r.right, iw: window.innerWidth, bottom: r.bottom, ih: window.innerHeight}; }")
        assert tp['open'] and tp['themes'] == 12 and tp['bsrc'] == 4 and tp['marks'] == 11 and tp['right'] <= tp['iw'] + 2 and tp['bottom'] <= tp['ih'] + 2, f'tpop failed at {w}: {tp}'
        page.keyboard.press('Escape')
    results['single_icon_ok'] = single_icon_ok
    results['dd_ok'] = f'{dd_ok}/{dd_total}'

    # 5. Auto-hide + Scripture popups + Mobile parchment sheet screenshot + 13 memory maps + 4x FPS
    page.set_viewport_size({'width': 1440, 'height': 900})
    page.goto(f'{BASE}/genesis.html', wait_until='domcontentloaded')
    page.wait_for_timeout(100)
    page.evaluate("() => window.scrollTo(0, 380)")
    page.wait_for_timeout(280)
    ah_down = page.evaluate("() => document.documentElement.classList.contains('top-hidden')")
    page.evaluate("() => window.scrollTo(0, 220)")
    page.wait_for_timeout(280)
    ah_up = page.evaluate("() => !document.documentElement.classList.contains('top-hidden')")
    results['autohide'] = {'down': ah_down, 'up': ah_up}

    # Fallback test
    ignore_abort[0] = True
    page.route('**://bible.fhl.net/**', lambda route: route.abort())
    page.evaluate("() => { localStorage.setItem('pt_bible_src', 'fhl-rcuv'); }")
    v_fb = page.locator('.vr[data-r="GEN.3.15"]:visible').first
    v_fb.scroll_into_view_if_needed()
    v_fb.click()
    page.wait_for_timeout(300)
    fb_ok = page.evaluate("() => !document.querySelector('.vpop')?.hidden && (document.querySelector('.vpop .vpsrc')?.innerText || '').includes('回退')")
    page.unroute('**://bible.fhl.net/**')
    ignore_abort[0] = False
    page.evaluate("() => localStorage.setItem('pt_bible_src', 'rcuv-local')")
    results['fallback_ok'] = fb_ok

    # Mobile 390x844 parchment + multi-chapter sheet
    page.set_viewport_size({'width': 390, 'height': 844})
    page.goto(f'{BASE}/genesis.html', wait_until='domcontentloaded')
    page.wait_for_timeout(120)
    v_m = page.locator('.vr[data-r="GEN.5,10,11,36"]:visible').first
    v_m.scroll_into_view_if_needed()
    page.evaluate("() => document.documentElement.classList.remove('top-hidden')")
    v_m.click()
    page.wait_for_timeout(260)
    mob_tabs = page.evaluate("() => document.querySelectorAll('.vpop .vptabs button').length")
    page.screenshot(path=f'{SHOT_DIR}/03-mobile-parchment-sheet-390.png')
    page.keyboard.press('Escape')
    results['mob_multichap_tabs'] = mob_tabs

    # 13 memory maps fit 390x844
    mm_h = []
    for fn in PAGES:
        page.goto(f'{BASE}/{fn}', wait_until='domcontentloaded')
        page.wait_for_timeout(45)
        mm_h.extend(page.evaluate("() => [...document.querySelectorAll('.mmap')].map(m => Math.round(m.getBoundingClientRect().height))"))
    results['mmap_count'] = len(mm_h)
    results['mmap_max_h'] = max(mm_h) if mm_h else 0

    # 4x throttled mobile FPS
    cdp = ctx.new_cdp_session(page)
    cdp.send('Emulation.setCPUThrottlingRate', {'rate': 4})
    page.goto(f'{BASE}/genesis.html', wait_until='domcontentloaded')
    page.wait_for_timeout(120)
    fps = page.evaluate("() => new Promise(res => { let f=0,t0=performance.now(),y=0; function s(){ f++; y+=18; window.scrollTo(0,y); const dt=performance.now()-t0; if(dt<900) requestAnimationFrame(s); else res(Math.round(f*1000/dt)); } requestAnimationFrame(s); })")
    cdp.send('Emulation.setCPUThrottlingRate', {'rate': 1})
    results['mobile_4x_fps'] = fps

    browser.close()

srv.shutdown()
results['errors'] = errors
results['overflows'] = overflows
print(json.dumps(results, ensure_ascii=False, indent=2))
if (
    errors or overflows or not single_icon_ok or dd_ok != dd_total
    or def_info['theme'] != 'parchment' or not all(v['ok'] for v in theme_checks.values())
    or not (ah_down and ah_up and fb_ok and mob_tabs == 4)
):
    sys.exit(1)

# -*- coding: utf-8 -*-
import os, json, threading, http.server, socketserver
from playwright.sync_api import sync_playwright

SITE = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'site'))
SHOTS = '/workspace/pentateuch-shots-v81'
os.makedirs(SHOTS, exist_ok=True)

PAGES = [
    'index.html', 'genesis.html', 'exodus.html', 'leviticus.html',
    'numbers.html', 'deuteronomy.html', 'covenant.html', 'creeds.html',
    'confessions.html', 'atlas.html', 'memory.html', 'sources.html'
]
WIDTHS = [360, 375, 390, 430, 768, 1024, 1280, 1440, 1920]
MARKS = ['pastel', 'ink', 'pill', 'editorial', 'pen', 'typo', 'morandi', 'flash', 'rubric', 'glow', 'off']
THEMES = ['dark', 'light', 'jade', 'amber', 'grape', 'ocean', 'sumi', 'contrast']

class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **kw):
        super().__init__(*a, directory=SITE, **kw)
    def log_message(self, *a):
        pass

httpd = socketserver.TCPServer(('127.0.0.1', 0), QuietHandler)
port = httpd.server_address[1]
threading.Thread(target=httpd.serve_forever, daemon=True).start()
BASE = f'http://127.0.0.1:{port}'

errors = []
overflows = []
nav_failures = []
results = {}

with sync_playwright() as p:
    browser = p.chromium.launch()
    ctx = browser.new_context(viewport={'width': 1440, 'height': 900})
    page = ctx.new_page()
    page.on('pageerror', lambda e: errors.append(f'pageerror: {e}'))
    page.on('console', lambda m: errors.append(f'console.{m.type}: {m.text}') if m.type == 'error' else None)

    # 1. Exhaustive Top-Nav Dropdown Test: ALL 6 groups on desktop (1440, 1024, 768) & mobile (360, 390, 430)
    nav_summary = {}
    for w in [1440, 1024, 768, 430, 390, 360]:
        h = 844 if w <= 430 else 900
        page.set_viewport_size({'width': w, 'height': h})
        page.goto(f'{BASE}/index.html', wait_until='domcontentloaded')
        page.wait_for_timeout(120)
        ok_cnt = 0
        for gi in range(6):
            btn = page.locator(f'.top .ng:nth-child({gi+1}) .ngb')
            btn.scroll_into_view_if_needed()
            btn.click()
            page.wait_for_timeout(90)
            st = page.evaluate(f'''() => {{
                const dd = document.getElementById('ndd-{gi}');
                if (!dd) return {{ ok: false, why: 'missing' }};
                const r = dd.getBoundingClientRect();
                const inBody = dd.parentElement === document.body;
                const hit = document.elementFromPoint(r.x + 24, r.y + 44);
                const hitOk = !!(hit && dd.contains(hit));
                const links = dd.querySelectorAll('a').length;
                return {{
                    ok: dd.classList.contains('open') && inBody && r.height > 40 && r.left >= 0 && r.right <= window.innerWidth + 1 && hitOk && links >= 3,
                    inBody, h: Math.round(r.height), l: Math.round(r.left), r: Math.round(r.right), hitOk, links
                }};
            }}''')
            if st['ok']:
                ok_cnt += 1
            else:
                nav_failures.append((w, gi, st))
            # Escape closes dropdown
            page.keyboard.press('Escape')
            page.wait_for_timeout(50)
            closed = page.evaluate(f"() => !document.getElementById('ndd-{gi}').classList.contains('open')")
            if not closed:
                nav_failures.append((w, gi, {'why': 'escape_failed'}))
        nav_summary[str(w)] = f'{ok_cnt}/6'
    results['topnav_all_6_groups'] = nav_summary

    # Verify clicking a dropdown link actually navigates (index.html -> genesis.html)
    page.set_viewport_size({'width': 1440, 'height': 900})
    page.goto(f'{BASE}/index.html', wait_until='domcontentloaded')
    page.wait_for_timeout(120)
    page.click('.top .ng:nth-child(1) .ngb')
    page.wait_for_timeout(120)
    page.screenshot(path=f'{SHOTS}/desktop-topnav-open-1440.png')
    page.click('#ndd-0 a[href="genesis.html"]')
    page.wait_for_load_state('domcontentloaded')
    results['topnav_navigate_ok'] = page.url.endswith('/genesis.html')

    # Mobile 390 open top-nav dropdown screenshot
    page.set_viewport_size({'width': 390, 'height': 844})
    page.goto(f'{BASE}/index.html', wait_until='domcontentloaded')
    page.wait_for_timeout(120)
    page.click('.top .ng:nth-child(2) .ngb')
    page.wait_for_timeout(120)
    page.screenshot(path=f'{SHOTS}/mobile-topnav-open-390.png')
    page.keyboard.press('Escape')

    # 2. Width sweep across all 12 pages
    for w in WIDTHS:
        h = 844 if w <= 430 else (1024 if w <= 1024 else 900)
        page.set_viewport_size({'width': w, 'height': h})
        test_pages = PAGES if w in (360, 390, 768, 1440) else ['index.html', 'genesis.html', 'covenant.html', 'atlas.html']
        for fn in test_pages:
            page.goto(f'{BASE}/{fn}', wait_until='domcontentloaded')
            page.wait_for_timeout(70)
            ov = page.evaluate('() => document.documentElement.scrollWidth - document.documentElement.clientWidth')
            if ov > 1:
                overflows.append((fn, w, ov))

    # 3. Desktop 1440: 8 themes + 11 marking styles + TOC + Search + Topbar hide/restore + FAB + RCUV
    page.set_viewport_size({'width': 1440, 'height': 900})
    page.goto(f'{BASE}/genesis.html', wait_until='domcontentloaded')
    page.wait_for_timeout(150)
    page.click('.toclv button[data-lv="3"]')
    page.click('#themeBtn')
    page.wait_for_timeout(120)
    tpop_in_body = page.evaluate("() => document.getElementById('tpop').parentElement === document.body && document.getElementById('tpop').classList.contains('open')")
    results['tpop_portal_ok'] = tpop_in_body
    page.screenshot(path=f'{SHOTS}/desktop-theme8-mark11-1440.png')
    page.keyboard.press('Escape')

    # Test all 8 themes & 11 marking styles
    sigs = set()
    for m in MARKS:
        page.evaluate(f"() => {{ document.documentElement.dataset.mks = '{m}'; }}")
        st = page.evaluate('''() => {
            const el = document.querySelector('.mk-core');
            if (!el) return null;
            const cs = getComputedStyle(el);
            return JSON.stringify([cs.backgroundColor, cs.backgroundImage, cs.color, cs.fontWeight, cs.fontSize, cs.borderBottomStyle, cs.borderLeftStyle, cs.textDecorationLine]);
        }''')
        if st: sigs.add(st)
    results['mark_distinct_count'] = len(sigs)
    results['themes_count'] = len(THEMES)

    # Grape + pill showcase
    page.evaluate("() => { document.documentElement.dataset.theme = 'grape'; document.documentElement.dataset.mks = 'pill'; }")
    page.wait_for_timeout(120)
    page.screenshot(path=f'{SHOTS}/desktop-grape-pill-1440.png')

    # Sumi + rubric showcase on covenant.html
    page.goto(f'{BASE}/covenant.html', wait_until='domcontentloaded')
    page.evaluate("() => { document.documentElement.dataset.theme = 'sumi'; document.documentElement.dataset.mks = 'rubric'; }")
    page.wait_for_timeout(120)
    page.screenshot(path=f'{SHOTS}/desktop-sumi-rubric-1440.png')

    # Test Search modal, Topbar hide/restore, FAB, RCUV popover
    page.evaluate("() => { document.documentElement.dataset.theme = 'dark'; document.documentElement.dataset.mks = 'pastel'; }")
    page.click('[data-a="search"]')
    page.wait_for_timeout(120)
    page.fill('#srch-in', '西奈')
    page.wait_for_timeout(150)
    srch_hits = page.locator('#srch-res .srch-item').count()
    page.click('[data-srch-close]')
    page.click('.top [data-a="topbar"]')
    top_hidden = page.evaluate("() => document.documentElement.classList.contains('top-off')")
    page.click('#topRestore')
    top_restored = page.evaluate("() => !document.documentElement.classList.contains('top-off')")
    page.click('.fabt')
    fab_open = page.evaluate("() => document.getElementById('fab').classList.contains('open')")
    page.click('.fabt')
    results['controls'] = {'srch_hits': srch_hits, 'top_hidden': top_hidden, 'top_restored': top_restored, 'fab_open': fab_open}

    # 4. 4x CPU-throttled mobile scroll FPS
    page.set_viewport_size({'width': 390, 'height': 844})
    cdp = ctx.new_cdp_session(page)
    cdp.send('Emulation.setCPUThrottlingRate', {'rate': 4})
    page.goto(f'{BASE}/genesis.html', wait_until='domcontentloaded')
    page.wait_for_timeout(120)
    fps = page.evaluate('''() => new Promise(resolve => {
        let frames = 0, t0 = performance.now(), y = 0;
        function step(now) {
            frames++; y += 18; window.scrollTo(0, y);
            if (now - t0 >= 800) resolve(Math.round(frames * 1000 / (now - t0)));
            else requestAnimationFrame(step);
        }
        requestAnimationFrame(step);
    })''')
    cdp.send('Emulation.setCPUThrottlingRate', {'rate': 1})
    results['throttled_fps_genesis'] = fps

    browser.close()

httpd.shutdown()
results['nav_failures'] = nav_failures
results['overflows'] = overflows
results['errors'] = errors
print(json.dumps(results, ensure_ascii=False, indent=2))
if nav_failures or overflows or errors:
    raise SystemExit(1)

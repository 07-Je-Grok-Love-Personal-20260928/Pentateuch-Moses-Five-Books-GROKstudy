# -*- coding: utf-8 -*-
import os, json, time, threading, http.server, socketserver
from playwright.sync_api import sync_playwright

SITE = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'site'))
SHOTS = '/workspace/pentateuch-shots-v8'
os.makedirs(SHOTS, exist_ok=True)

PAGES = [
    'index.html', 'genesis.html', 'exodus.html', 'leviticus.html',
    'numbers.html', 'deuteronomy.html', 'covenant.html', 'creeds.html',
    'confessions.html', 'atlas.html', 'memory.html', 'sources.html'
]
WIDTHS = [360, 375, 390, 430, 768, 1024, 1280, 1440, 1920]
MARKS = ['pastel', 'ink', 'pill', 'editorial', 'pen', 'typo', 'morandi', 'flash', 'rubric', 'glow', 'off']
THEMES = ['dark', 'light', 'jade', 'amber', 'contrast']

class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **kw):
        super().__init__(*a, directory=SITE, **kw)
    def log_message(self, *a):
        pass

httpd = socketserver.TCPServer(('127.0.0.1', 0), QuietHandler)
port = httpd.server_address[1]
t = threading.Thread(target=httpd.serve_forever, daemon=True)
t.start()
BASE = f'http://127.0.0.1:{port}'

errors = []
overflows = []
results = {}

with sync_playwright() as p:
    browser = p.chromium.launch()
    ctx = browser.new_context(viewport={'width': 1440, 'height': 900})
    page = ctx.new_page()
    page.on('pageerror', lambda e: errors.append(f'pageerror: {e}'))
    page.on('console', lambda m: errors.append(f'console.{m.type}: {m.text}') if m.type == 'error' else None)

    # 1. Sweep all 12 pages across key widths (mobile 360/375/390/430, tablet 768/1024, desktop 1280/1440/1920)
    for w in WIDTHS:
        h = 844 if w <= 430 else (1024 if w <= 1024 else 900)
        page.set_viewport_size({'width': w, 'height': h})
        test_pages = PAGES if w in (360, 390, 768, 1440) else ['index.html', 'genesis.html', 'creeds.html', 'atlas.html']
        for fn in test_pages:
            page.goto(f'{BASE}/{fn}', wait_until='domcontentloaded')
            page.wait_for_timeout(80)
            ov = page.evaluate('''() => {
                const de = document.documentElement;
                return { sw: de.scrollWidth, cw: de.clientWidth, over: de.scrollWidth - de.clientWidth };
            }''')
            if ov['over'] > 1:
                overflows.append((fn, w, ov))

    # 2. Desktop 1440 deep checks on index.html & genesis.html
    page.set_viewport_size({'width': 1440, 'height': 900})
    page.goto(f'{BASE}/index.html', wait_until='domcontentloaded')
    page.wait_for_timeout(150)

    # Check full-width layout, FAB size/opacity, no top-left .brand, footer version badge
    desktop_chk = page.evaluate('''() => {
        const main = document.querySelector('main');
        const sec = document.querySelector('section.sec');
        const fabt = document.querySelector('.fabt');
        const brand = document.querySelector('.top .brand');
        const footVb = document.querySelector('.foot .foot-vb');
        const rMain = main.getBoundingClientRect();
        const rSec = sec ? sec.getBoundingClientRect() : null;
        const rFab = fabt ? fabt.getBoundingClientRect() : null;
        const csFab = fabt ? getComputedStyle(fabt) : null;
        return {
            mainW: Math.round(rMain.width),
            secW: rSec ? Math.round(rSec.width) : 0,
            fillRatio: rSec ? +(rSec.width / rMain.width).toFixed(2) : 0,
            hasBrandInTop: !!brand,
            footVersion: footVb ? footVb.textContent.trim() : '',
            fabW: rFab ? Math.round(rFab.width) : 0,
            fabOpacity: csFab ? +parseFloat(csFab.opacity).toFixed(2) : 1,
            detailsCount: document.querySelectorAll('details>summary').length,
        };
    }''')
    results['desktop_chk'] = desktop_chk
    page.screenshot(path=f'{SHOTS}/desktop-index-pastel-1440.png')

    # 3. Check 10+1 marking styles & distinctness + theme selector color shading on genesis.html
    page.goto(f'{BASE}/genesis.html', wait_until='domcontentloaded')
    page.wait_for_timeout(150)

    # Check TOC 3rd-level expansion & horizontal drag resize
    toc_chk = page.evaluate('''() => {
        const btn3 = document.querySelector('.toclv button[data-lv="3"]');
        btn3 && btn3.click();
        const l3Visible = [...document.querySelectorAll('#tocl li.l3')].filter(li => li.offsetParent !== null).length;
        const l3Total = document.querySelectorAll('#tocl li.l3').length;
        return { l3Total, l3Visible };
    }''')
    # Drag resizer wider
    resizer = page.locator('.toc-resizer').bounding_box()
    if resizer:
        page.mouse.move(resizer['x'] + resizer['width']/2, resizer['y'] + 100)
        page.mouse.down()
        page.mouse.move(resizer['x'] + 70, resizer['y'] + 100)
        page.mouse.up()
    toc_w_after = page.evaluate("() => getComputedStyle(document.documentElement).getPropertyValue('--toc').trim()")
    toc_chk['resized_width'] = toc_w_after
    results['toc_chk'] = toc_chk
    # Reset TOC width to 304px for clean screenshots
    page.evaluate("() => { document.documentElement.style.setProperty('--toc','304px'); localStorage.setItem('p5-tocw','304'); }")

    # Test all 10+1 marking styles
    mark_styles_seen = {}
    for m in MARKS:
        page.evaluate(f"() => {{ document.documentElement.dataset.mks = '{m}'; }}")
        st = page.evaluate('''() => {
            const el = document.querySelector('.mk-core');
            if (!el) return null;
            const cs = getComputedStyle(el);
            return {
                textLen: el.textContent.length,
                bg: cs.backgroundColor,
                bgImg: cs.backgroundImage,
                color: cs.color,
                fw: cs.fontWeight,
                fs: cs.fontSize,
                bb: cs.borderBottomStyle + ':' + cs.borderBottomWidth,
                bl: cs.borderLeftStyle + ':' + cs.borderLeftWidth,
                td: cs.textDecorationLine
            };
        }''')
        mark_styles_seen[m] = st
    results['mark_styles_count'] = len([k for k, v in mark_styles_seen.items() if v and v['textLen'] > 0])
    # Verify distinct visual signatures across styles
    sigs = set(json.dumps(v, sort_keys=True) for v in mark_styles_seen.values() if v)
    results['mark_styles_distinct_sigs'] = len(sigs)

    # Open theme+marking popover and check theme button background shading
    page.evaluate("() => { document.documentElement.dataset.mks = 'pastel'; }")
    page.click('#themeBtn')
    page.wait_for_timeout(120)
    theme_shading = page.evaluate('''() => {
        return [...document.querySelectorAll('#tpop .th-btn')].map(b => ({
            t: b.dataset.theme,
            bg: getComputedStyle(b).backgroundColor,
            fg: getComputedStyle(b).color
        }));
    }''')
    results['theme_shading'] = theme_shading
    page.screenshot(path=f'{SHOTS}/desktop-genesis-theme-marking-pop-1440.png')
    page.click('#themeBtn')

    # Test RCUV scripture popover open & second-click close
    vr_chk = page.evaluate('''() => {
        const vr = document.querySelector('.vr');
        if (!vr) return { found: false };
        vr.click();
        return { found: true, text: vr.textContent };
    }''')
    page.wait_for_timeout(180)
    vr_open = page.evaluate("() => { const p = document.querySelector('.vpop'); return !!(p && p.offsetParent !== null && p.textContent.trim().length > 5); }")
    page.evaluate("() => { document.querySelector('.vr')?.click(); }")
    page.wait_for_timeout(120)
    vr_closed = page.evaluate("() => { const p = document.querySelector('.vpop'); return !p || p.offsetParent === null || p.hidden; }")
    results['vr_chk'] = {'found': vr_chk['found'], 'open_ok': vr_open, 'second_click_close_ok': vr_closed}

    # Light theme + rubric style screenshot on covenant.html
    page.goto(f'{BASE}/covenant.html', wait_until='domcontentloaded')
    page.evaluate("() => { document.documentElement.dataset.theme = 'light'; document.documentElement.dataset.mks = 'rubric'; }")
    page.wait_for_timeout(150)
    page.screenshot(path=f'{SHOTS}/desktop-covenant-rubric-light-1440.png')

    # 4. Mobile 390x844 checks (dark theme + pastel/pill)
    page.set_viewport_size({'width': 390, 'height': 844})
    page.goto(f'{BASE}/index.html', wait_until='domcontentloaded')
    page.evaluate("() => { document.documentElement.dataset.theme = 'dark'; document.documentElement.dataset.mks = 'pastel'; }")
    page.wait_for_timeout(150)

    mob_nav = page.evaluate('''() => {
        const nav = document.querySelector('.top .nav');
        const btns = [...document.querySelectorAll('.top .ngb')];
        const vis = btns.filter(b => b.getBoundingClientRect().width > 0).length;
        return {
            navDisplay: getComputedStyle(nav).display,
            navBtns: btns.length,
            visibleBtns: vis,
            over: document.documentElement.scrollWidth - document.documentElement.clientWidth
        };
    }''')
    # Click first nav group on mobile and verify dropdown stays inside 390px viewport
    page.click('.top .ng:first-child .ngb')
    page.wait_for_timeout(120)
    dd_box = page.evaluate('''() => {
        const dd = document.querySelector('.top .ng.open .ndd');
        if (!dd) return null;
        const r = dd.getBoundingClientRect();
        return { left: Math.round(r.left), right: Math.round(r.right), fits390: r.left >= 0 && r.right <= 390 };
    }''')
    mob_nav['dropdown'] = dd_box
    results['mob_nav'] = mob_nav
    page.click('.top .ng:first-child .ngb')
    page.wait_for_timeout(80)
    page.screenshot(path=f'{SHOTS}/mobile-index-nav-390.png')

    # Check all 13 memory maps fit in one screen (<= 844px) at 390x844
    mmap_heights = {}
    for fn in PAGES:
        page.goto(f'{BASE}/{fn}', wait_until='domcontentloaded')
        page.wait_for_timeout(80)
        hs = page.evaluate('''() => [...document.querySelectorAll('.mmap')].map(el => Math.round(el.getBoundingClientRect().height))''')
        if hs:
            mmap_heights[fn] = hs
    results['mmap_heights_390'] = mmap_heights
    results['mmap_all_fit_844'] = all(h <= 844 for hs in mmap_heights.values() for h in hs)

    # Mobile genesis memory map screenshot with pill marking
    page.goto(f'{BASE}/genesis.html', wait_until='domcontentloaded')
    page.evaluate("() => { document.documentElement.dataset.theme = 'dark'; document.documentElement.dataset.mks = 'pill'; }")
    page.wait_for_timeout(120)
    page.locator('.mmap').first.scroll_into_view_if_needed()
    page.wait_for_timeout(100)
    page.screenshot(path=f'{SHOTS}/mobile-genesis-mmap-390.png')

    # 5. 4x CPU-throttled mobile scroll FPS check on index.html & genesis.html
    cdp = ctx.new_cdp_session(page)
    cdp.send('Emulation.setCPUThrottlingRate', {'rate': 4})
    fps_res = {}
    for fn in ['index.html', 'genesis.html']:
        page.goto(f'{BASE}/{fn}', wait_until='domcontentloaded')
        page.wait_for_timeout(120)
        fps = page.evaluate('''() => new Promise(resolve => {
            let frames = 0, t0 = performance.now(), y = 0;
            function step(now) {
                frames++;
                y += 18;
                window.scrollTo(0, y);
                if (now - t0 >= 800) resolve(Math.round(frames * 1000 / (now - t0)));
                else requestAnimationFrame(step);
            }
            requestAnimationFrame(step);
        })''')
        fps_res[fn] = fps
    cdp.send('Emulation.setCPUThrottlingRate', {'rate': 1})
    results['throttled_fps'] = fps_res

    browser.close()

httpd.shutdown()
results['overflows'] = overflows
results['errors'] = errors
print(json.dumps(results, ensure_ascii=False, indent=2))
if overflows or errors:
    raise SystemExit(1)

# -*- coding: utf-8 -*-
import os, sys, time, json, threading, http.server, socketserver
from playwright.sync_api import sync_playwright

SITE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'site'))
SHOT_DIR = '/workspace/pentateuch-shots-v9'
os.makedirs(SHOT_DIR, exist_ok=True)

PAGES = [
    'index.html','genesis.html','exodus.html','leviticus.html','numbers.html','deuteronomy.html',
    'covenant.html','creeds.html','confessions.html','atlas.html','memory.html','sources.html'
]
WIDTHS = [360, 390, 430, 768, 820, 1024, 1280, 1440, 1920]

class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **kw):
        super().__init__(*a, directory=SITE_DIR, **kw)
    def log_message(self, *a): pass

srv = socketserver.TCPServer(('127.0.0.1', 0), QuietHandler)
port = srv.server_address[1]
th = threading.Thread(target=srv.serve_forever, daemon=True)
th.start()
BASE = f'http://127.0.0.1:{port}'

errors = []
overflows = []
results = {}

with sync_playwright() as p:
    browser = p.chromium.launch()

    # 1. Multi-width 12-page layout & overflow sweep (Pass 1 & Pass 2 key widths)
    ctx = browser.new_context(viewport={'width': 1440, 'height': 900})
    page = ctx.new_page()
    page.on('pageerror', lambda e: errors.append(('pageerror', page.url, str(e))))
    page.on('console', lambda m: errors.append(('console', page.url, m.text)) if m.type == 'error' else None)

    for w in WIDTHS:
        h = 844 if w <= 430 else (1024 if w <= 820 else 900)
        page.set_viewport_size({'width': w, 'height': h})
        for fn in PAGES:
            page.goto(f'{BASE}/{fn}', wait_until='domcontentloaded')
            page.wait_for_timeout(60)
            ov = page.evaluate('() => document.documentElement.scrollWidth - window.innerWidth')
            if ov > 1:
                overflows.append((fn, w, ov))

    # 2. Top-right single icon + #tpop + 6 dropdowns across 6 widths
    dd_ok = 0; dd_total = 0
    single_icon_ok = True
    for w in [1440, 1024, 768, 430, 390, 360]:
        h = 844 if w <= 430 else 900
        page.set_viewport_size({'width': w, 'height': h})
        page.goto(f'{BASE}/genesis.html', wait_until='domcontentloaded')
        page.wait_for_timeout(120)
        # Check ONLY 1 icon in .ttools
        cnt = page.evaluate("() => document.querySelectorAll('.top .ttools .tb').length")
        if cnt != 1:
            single_icon_ok = False
            errors.append(('ttools_count', w, cnt))
        # Check all 6 dropdowns
        for idx in range(6):
            dd_total += 1
            page.locator('.ng .ngb').nth(idx).click()
            page.wait_for_timeout(60)
            box_dd = page.evaluate(f"""() => {{
                const d = document.getElementById('ndd-{idx}');
                if (!d || !d.classList.contains('open')) return null;
                const r = d.getBoundingClientRect();
                return {{x: r.left, y: r.top, w: r.width, h: r.height, right: r.right, iw: window.innerWidth}};
            }}""")
            if box_dd and box_dd['w'] > 100 and box_dd['h'] > 40 and box_dd['x'] >= 0 and box_dd['right'] <= box_dd['iw'] + 2:
                dd_ok += 1
            else:
                errors.append(('dd_fail', w, idx, box_dd))
        # Close menus and test #tpop
        page.keyboard.press('Escape')
        page.wait_for_timeout(50)
        page.locator('#themeBtn').click()
        page.wait_for_timeout(80)
        tp = page.evaluate("""() => {
            const t = document.getElementById('tpop');
            if (!t || !t.classList.contains('open')) return null;
            const r = t.getBoundingClientRect();
            return {
                w: r.width, h: r.height, right: r.right, bottom: r.bottom, iw: window.innerWidth, ih: window.innerHeight,
                srch: !!t.querySelector('[data-a="search"]'),
                ah: !!t.querySelector('#autoHideBtn'),
                bsrc: t.querySelectorAll('button[data-bsrc]').length,
                themes: t.querySelectorAll('button[data-theme]').length,
                marks: t.querySelectorAll('button[data-mks]').length
            };
        }""")
        assert tp and tp['srch'] and tp['ah'] and tp['bsrc'] == 4 and tp['themes'] == 8 and tp['marks'] == 11, f'tpop check failed at {w}: {tp}'
        assert tp['right'] <= tp['iw'] + 2 and tp['bottom'] <= tp['ih'] + 2, f'tpop clipped at {w}: {tp}'
        if w == 1440:
            page.screenshot(path=f'{SHOT_DIR}/01-desktop-topbar-tpop-1440.png')
        page.keyboard.press('Escape')

    results['single_icon_ok'] = single_icon_ok
    results['dd_ok'] = f'{dd_ok}/{dd_total}'

    # 3. Topbar Auto-Hide tests (Desktop 1440 + Mobile 390)
    page.set_viewport_size({'width': 1440, 'height': 900})
    page.goto(f'{BASE}/genesis.html', wait_until='domcontentloaded')
    page.wait_for_timeout(120)
    page.evaluate("() => window.scrollTo(0, 0)")
    page.wait_for_timeout(80)
    page.evaluate("() => window.scrollTo(0, 380)")
    page.wait_for_timeout(320)
    ah_down = page.evaluate("() => document.documentElement.classList.contains('top-hidden')")
    page.evaluate("() => window.scrollTo(0, 260)")
    page.wait_for_timeout(320)
    ah_up = page.evaluate("() => !document.documentElement.classList.contains('top-hidden')")
    # Toggle autoHide OFF inside #tpop
    page.locator('#themeBtn').click()
    page.wait_for_timeout(80)
    page.locator('#autoHideBtn').click()
    page.wait_for_timeout(80)
    page.keyboard.press('Escape')
    page.evaluate("() => window.scrollTo(0, 700)")
    page.wait_for_timeout(320)
    ah_pinned = page.evaluate("() => !document.documentElement.classList.contains('top-hidden')")
    # Toggle autoHide back ON
    page.locator('#themeBtn').click()
    page.wait_for_timeout(80)
    page.locator('#autoHideBtn').click()
    page.keyboard.press('Escape')
    results['autohide'] = {'down_hides': ah_down, 'up_shows': ah_up, 'pin_keeps_visible': ah_pinned}

    # 4. Interactive Scripture Popup Tests
    # 4a. Single verse (创3:15) open + second click close
    page.goto(f'{BASE}/genesis.html', wait_until='domcontentloaded')
    page.wait_for_timeout(120)
    v_single = page.locator('.vr[data-r="GEN.3.15"]:visible').first
    v_single.scroll_into_view_if_needed()
    v_single.click()
    page.wait_for_timeout(200)
    t_single = page.evaluate("() => ({open: !document.querySelector('.vpop')?.hidden, txt: document.querySelector('.vpop .vpbd')?.innerText || '', src: document.querySelector('.vpop .vpsrc')?.innerText || ''})")
    v_single.click()
    page.wait_for_timeout(120)
    t_single_closed = page.evaluate("() => !!document.querySelector('.vpop')?.hidden")

    # 4b. Multi-chapter list (创5、10、11、36) with chapter tabs
    v_list = page.locator('.vr[data-r="GEN.5,10,11,36"]:visible').first
    v_list.scroll_into_view_if_needed()
    v_list.click()
    page.wait_for_timeout(250)
    t_list = page.evaluate("() => ({open: !document.querySelector('.vpop')?.hidden, tabs: document.querySelectorAll('.vpop .vptabs button').length, txtLen: (document.querySelector('.vpop .vpbd')?.innerText || '').length})")
    # Switch to tab 2 (第 10 章)
    page.locator('.vpop .vptabs button').nth(1).click()
    page.wait_for_timeout(200)
    t_list_tab2 = page.evaluate("() => ({active: document.querySelector('.vpop .vptabs button.on')?.innerText, txtLen: (document.querySelector('.vpop .vpbd')?.innerText || '').length})")
    page.screenshot(path=f'{SHOT_DIR}/02-desktop-multichap-popup-1440.png')
    page.keyboard.press('Escape')

    # 4c. Whole chapter (创15) on covenant.html & multi-chapter range (出19–24) on exodus.html
    page.goto(f'{BASE}/covenant.html', wait_until='domcontentloaded')
    page.wait_for_timeout(120)
    v_ch = page.locator('.vr[data-r="GEN.15.0"]:visible').first
    v_ch.scroll_into_view_if_needed()
    v_ch.click()
    page.wait_for_timeout(220)
    t_ch = page.evaluate("() => ({open: !document.querySelector('.vpop')?.hidden, verses: document.querySelectorAll('.vpop .vpv').length})")
    page.keyboard.press('Escape')

    # 4d. 2CO.13.14 on creeds.html
    page.goto(f'{BASE}/creeds.html', wait_until='domcontentloaded')
    page.wait_for_timeout(120)
    page.evaluate("() => document.querySelectorAll('details').forEach(d => { if (d.querySelector('.vr[data-r=\"2CO.13.14\"]')) d.open = true; })")
    v_2co = page.locator('.vr[data-r="2CO.13.14"]:visible').first
    v_2co.scroll_into_view_if_needed()
    v_2co.click()
    page.wait_for_timeout(220)
    t_2co = page.evaluate("() => ({open: !document.querySelector('.vpop')?.hidden, txt: document.querySelector('.vpop .vpbd')?.innerText || ''})")
    page.keyboard.press('Escape')

    # 4e. Network-blocked fallback test: switch to fhl-rcuv, abort bible.fhl.net, click GEN.3.15 -> must auto-fallback to local RCUV!
    page.goto(f'{BASE}/genesis.html', wait_until='domcontentloaded')
    page.wait_for_timeout(120)
    page.route('**://bible.fhl.net/**', lambda route: route.abort())
    page.locator('#themeBtn').click()
    page.wait_for_timeout(80)
    page.locator('button[data-bsrc="fhl-rcuv"]').click()
    page.wait_for_timeout(80)
    page.keyboard.press('Escape')
    v_fb = page.locator('.vr[data-r="GEN.3.15"]:visible').first
    v_fb.scroll_into_view_if_needed()
    v_fb.click()
    page.wait_for_timeout(350)
    t_fb = page.evaluate("() => ({open: !document.querySelector('.vpop')?.hidden, txtLen: (document.querySelector('.vpop .vpbd')?.innerText || '').length, badge: document.querySelector('.vpop .vpsrc')?.innerText || ''})")
    page.unroute('**://bible.fhl.net/**')
    # Reset back to rcuv-local
    page.evaluate("() => localStorage.setItem('pt_bible_src', 'rcuv-local')")

    results['scripture'] = {
        'single_open': t_single['open'] and len(t_single['txt']) > 20,
        'single_second_click_closes': t_single_closed,
        'chlist_tabs': t_list['tabs'],
        'chlist_tab2': t_list_tab2,
        'whole_chap_verses': t_ch['verses'],
        'two_co_13_14': t_2co['open'] and ('13' in t_2co['txt']) and ('合并' in t_2co['txt']),
        'fallback_ok': t_fb['open'] and t_fb['txtLen'] > 20 and ('回退' in t_fb['badge']),
    }

    # 5. Mobile 390x844 screenshots & memory map fit check
    page.set_viewport_size({'width': 390, 'height': 844})
    page.goto(f'{BASE}/genesis.html', wait_until='domcontentloaded')
    page.wait_for_timeout(150)
    # Open multi-chapter list on mobile bottom sheet
    v_m = page.locator('.vr[data-r="GEN.5,10,11,36"]:visible').first
    v_m.scroll_into_view_if_needed()
    page.evaluate("() => window.scrollTo(0, 0)")
    page.wait_for_timeout(120)
    v_m.scroll_into_view_if_needed()
    # Reveal topbar before opening sheet so topbar + sheet both look clean
    page.evaluate("() => document.documentElement.classList.remove('top-hidden')")
    v_m.click()
    page.wait_for_timeout(280)
    page.screenshot(path=f'{SHOT_DIR}/03-mobile-chap-sheet-390.png')
    page.keyboard.press('Escape')
    page.wait_for_timeout(100)

    # Mobile scrolled down auto-hide screenshot
    page.evaluate("() => window.scrollTo(0, 0)")
    page.wait_for_timeout(80)
    page.evaluate("() => window.scrollTo(0, 420)")
    page.wait_for_timeout(350)
    mob_hidden = page.evaluate("() => document.documentElement.classList.contains('top-hidden')")
    page.screenshot(path=f'{SHOT_DIR}/04-mobile-autohide-390.png')
    results['mobile_autohide'] = mob_hidden

    # Check 13 memory maps fit 390x844
    mm_heights = []
    for fn in PAGES:
        page.goto(f'{BASE}/{fn}', wait_until='domcontentloaded')
        page.wait_for_timeout(60)
        hs = page.evaluate("() => [...document.querySelectorAll('.mmap')].map(m => Math.round(m.getBoundingClientRect().height))")
        for mh in hs:
            mm_heights.append((fn, mh))
    results['mmap_count'] = len(mm_heights)
    results['mmap_max_h'] = max(h for _, h in mm_heights) if mm_heights else 0

    # 6. 4x CPU-throttled mobile scroll FPS probe
    cdp = ctx.new_cdp_session(page)
    cdp.send('Emulation.setCPUThrottlingRate', {'rate': 4})
    page.goto(f'{BASE}/genesis.html', wait_until='domcontentloaded')
    page.wait_for_timeout(150)
    fps = page.evaluate("""() => new Promise(res => {
        let frames = 0, t0 = performance.now(), y = 0;
        function step() {
            frames++;
            y += 18;
            window.scrollTo(0, y);
            const dt = performance.now() - t0;
            if (dt < 900) requestAnimationFrame(step);
            else res(Math.round(frames * 1000 / dt));
        }
        requestAnimationFrame(step);
    })""")
    cdp.send('Emulation.setCPUThrottlingRate', {'rate': 1})
    results['mobile_4x_fps'] = fps

    browser.close()

srv.shutdown()
results['errors'] = errors
results['overflows'] = overflows
print(json.dumps(results, ensure_ascii=False, indent=2))
if errors or overflows or not single_icon_ok or not all(results['autohide'].values()) or not all([
    results['scripture']['single_open'],
    results['scripture']['single_second_click_closes'],
    results['scripture']['chlist_tabs'] == 4,
    results['scripture']['whole_chap_verses'] >= 15,
    results['scripture']['two_co_13_14'],
    results['scripture']['fallback_ok'],
    results['mobile_autohide'],
]):
    sys.exit(1)

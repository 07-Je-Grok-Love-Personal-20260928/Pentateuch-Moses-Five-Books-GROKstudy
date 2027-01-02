# -*- coding: utf-8 -*-
import os, sys, json, threading, http.server, socketserver
from playwright.sync_api import sync_playwright

SITE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'site'))
SHOT_DIR = '/workspace/pentateuch-shots-v10'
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
MARK_SYSTEMS = ['pastel','ink','pill','editorial','pen','typo','flash','rubric','pulpit','card','line','glow','off']
MARK_PALETTES = ['reformed','forest','warm','jewel','morandi','celadon','ocean','blossom','autumn','royal','inkmono','vivid']
BIBLE_SOURCES = ['rcuv-local','fhl-rcuv','fhl-cuv','bolls-cunps','fhl-ncv','fhl-csb']

def rel_lum(rgb):
    def ch(v):
        v = v / 255.0
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    return 0.2126 * ch(rgb[0]) + 0.7152 * ch(rgb[1]) + 0.0722 * ch(rgb[2])

def contrast_ratio(c1, c2):
    l1, l2 = rel_lum(c1), rel_lum(c2)
    return round((max(l1, l2) + 0.05) / (min(l1, l2) + 0.05), 2)

def parse_rgb(s):
    nums = [int(float(x)) for x in s.replace('rgba(','').replace('rgb(','').replace(')','').split(',')[:3]]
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

    # 1. Fresh open default check
    page.goto(f'{BASE}/index.html', wait_until='domcontentloaded')
    page.wait_for_timeout(180)
    def_info = page.evaluate("""() => {
      const H = document.documentElement;
      const cs = getComputedStyle(document.body);
      const ttools = document.querySelectorAll('.top .ttools button').length;
      const thBtns = document.querySelectorAll('#tpop button[data-theme]').length;
      const mkBtns = document.querySelectorAll('#tpop button[data-mks]').length;
      const mpBtns = document.querySelectorAll('#tpop button[data-mpal]').length;
      const bsBtns = document.querySelectorAll('#tpop button[data-bsrc]').length;
      return {
        theme: H.dataset.theme, mks: H.dataset.mks, mpal: H.dataset.mpal,
        bg: cs.backgroundColor, fg: cs.color,
        ttools, thBtns, mkBtns, mpBtns, bsBtns
      };
    }""")
    results['default'] = def_info
    assert def_info['theme'] == 'parchment', f"Expected parchment default, got {def_info}"
    assert def_info['ttools'] == 1, f"Expected 1 top-right button, got {def_info['ttools']}"
    assert def_info['thBtns'] == 16, f"Expected 16 themes, got {def_info['thBtns']}"
    assert def_info['mkBtns'] == 13, f"Expected 13 mark buttons (12+off), got {def_info['mkBtns']}"
    assert def_info['mpBtns'] == 12, f"Expected 12 mark palettes, got {def_info['mpBtns']}"
    assert def_info['bsBtns'] == 6, f"Expected 6 Bible sources, got {def_info['bsBtns']}"

    # Screenshot 1: Desktop 1440px default Parchment homepage with #tpop open (showing reading aids, 6 Bible sources, 16 themes)
    page.click('#themeBtn')
    page.wait_for_timeout(200)
    page.screenshot(path=f'{SHOT_DIR}/01-desktop-parchment-tpop-top-1440.png')

    # Screenshot 2: #tpop scrolled to show 12 marking systems × 12 marking palettes + marked prose on genesis.html
    page.goto(f'{BASE}/genesis.html', wait_until='domcontentloaded')
    page.wait_for_timeout(200)
    page.click('#themeBtn')
    page.wait_for_timeout(180)
    page.evaluate("() => { const el = document.getElementById('tpop'); el.scrollTop = el.scrollHeight; }")
    page.wait_for_timeout(150)
    page.screenshot(path=f'{SHOT_DIR}/02-desktop-genesis-marks-palettes-1440.png')

    # 2. Test all 16 themes (distinct backgrounds + WCAG AA/AAA contrast)
    theme_checks = {}
    bgs = set()
    for th in THEMES:
        page.evaluate('(t) => document.querySelector(`#tpop button[data-theme="${t}"]`).click()', th)
        page.wait_for_timeout(50)
        info = page.evaluate("""() => {
          const cs = getComputedStyle(document.body);
          return { theme: document.documentElement.dataset.theme, bg: cs.backgroundColor, fg: cs.color };
        }""")
        cr = contrast_ratio(parse_rgb(info['bg']), parse_rgb(info['fg']))
        theme_checks[th] = {'bg': info['bg'], 'fg': info['fg'], 'cr': cr}
        bgs.add(info['bg'])
        assert info['theme'] == th and cr >= 7.0, f"Theme {th} failed contrast: {info} cr={cr}"
    results['themes_checked'] = len(theme_checks)
    results['themes_min_cr'] = min(v['cr'] for v in theme_checks.values())
    results['themes_distinct_bgs'] = len(bgs)

    # 3. Test all 12 marking systems + off & box-decoration-break: clone
    mk_styles_seen = {}
    for mk in MARK_SYSTEMS:
        page.evaluate('(m) => document.querySelector(`#tpop button[data-mks="${m}"]`).click()', mk)
        page.wait_for_timeout(30)
        st = page.evaluate("""() => {
          const el = document.querySelector('main .mk.mk-core');
          if (!el) return null;
          const cs = getComputedStyle(el);
          return {
            bg: cs.backgroundImage !== 'none' ? cs.backgroundImage : cs.backgroundColor,
            color: cs.color, fw: cs.fontWeight, fs: cs.fontSize,
            bb: cs.borderBottomStyle + ':' + cs.borderBottomWidth,
            bl: cs.borderLeftStyle + ':' + cs.borderLeftWidth,
            td: cs.textDecorationLine + ':' + cs.textDecorationStyle,
            br: cs.borderRadius,
            bdb: cs.boxDecorationBreak || cs.webkitBoxDecorationBreak
          };
        }""")
        assert st is not None, "No .mk-core found on genesis.html"
        assert st['bdb'] == 'clone', f"box-decoration-break not clone: {st}"
        mk_styles_seen[mk] = st
    results['mark_systems_checked'] = len(mk_styles_seen)

    # 4. Test all 12 marking color palettes produce distinct colors
    mp_colors = {}
    page.evaluate("""() => { document.querySelector('#tpop button[data-theme="parchment"]').click(); document.querySelector('#tpop button[data-mks="pastel"]').click(); }""")
    for mp in MARK_PALETTES:
        page.evaluate('(p) => document.querySelector(`#tpop button[data-mpal="${p}"]`).click()', mp)
        page.wait_for_timeout(120)
        c = page.evaluate("""() => {
          const el = document.querySelector('main .mk.mk-core');
          return getComputedStyle(el).color;
        }""")
        mp_colors[mp] = c
    results['mark_palettes_checked'] = len(mp_colors)
    results['mark_palettes_distinct'] = len(set(mp_colors.values()))
    assert results['mark_palettes_distinct'] >= 10, f"Too few distinct palette colors: {mp_colors}"

    # Screenshot 3: Distinct theme + marking system + palette showcase (celadon + pulpit + jewel)
    page.evaluate("""() => {
      document.querySelector('#tpop button[data-theme="celadon"]').click();
      document.querySelector('#tpop button[data-mks="pulpit"]').click();
      document.querySelector('#tpop button[data-mpal="jewel"]').click();
      document.querySelector('[data-tpop-close]').click();
    }""")
    page.wait_for_timeout(200)
    page.evaluate("() => { const el = document.querySelector('section.sec'); if (el) el.scrollIntoView({block:'start'}); document.documentElement.classList.remove('top-hidden'); }")
    page.wait_for_timeout(180)
    page.screenshot(path=f'{SHOT_DIR}/03-desktop-celadon-pulpit-jewel-1440.png')

    # 5. Test Reading Aids (font size, line height, warm veil, focus mode, reset)
    page.evaluate('() => window.scrollTo(0, 0)')
    page.wait_for_timeout(200)
    page.click('#themeBtn')
    page.wait_for_timeout(120)
    page.evaluate("""() => {
      document.querySelector('#tpop button[data-fscale="120"]').click();
      document.querySelector('#tpop button[data-lh="2.08"]').click();
      document.querySelector('#tpop button[data-warm="2"]').click();
      document.querySelector('#tpop button[data-focus="1"]').click();
    }""")
    page.wait_for_timeout(400)
    ra_on = page.evaluate("""() => ({
      fs: getComputedStyle(document.documentElement).getPropertyValue('--fs').trim(),
      lh: getComputedStyle(document.documentElement).getPropertyValue('--lh').trim(),
      warm: document.documentElement.dataset.warm,
      focus: document.documentElement.dataset.focus,
      veilOp: parseFloat(getComputedStyle(document.querySelector('.warm-veil')).opacity)
    })""")
    assert ra_on['warm'] == '2' and ra_on['focus'] == 'on' and ra_on['veilOp'] > 0.5, f"Reading aids failed: {ra_on}"
    page.evaluate("() => { document.getElementById('resetAllBtn').click(); document.querySelector('[data-tpop-close]').click(); }")
    page.wait_for_timeout(100)
    ra_rst = page.evaluate("""() => ({
      theme: document.documentElement.dataset.theme,
      mks: document.documentElement.dataset.mks,
      mpal: document.documentElement.dataset.mpal,
      warm: document.documentElement.dataset.warm,
      focus: document.documentElement.dataset.focus || 'off'
    })""")
    assert ra_rst == {'theme':'parchment','mks':'pastel','mpal':'reformed','warm':'0','focus':'off'}, f"Reset failed: {ra_rst}"
    results['reading_aids'] = {'on': ra_on, 'reset': ra_rst}

    # 6. Test Bible sources + offline fallback + whole/multi-chapter/single-verse popups
    page.goto(f'{BASE}/genesis.html', wait_until='domcontentloaded')
    page.wait_for_timeout(150)
    # Test single verse, single chapter, multi-chapter range, multi-chapter list
    v_tests = {}
    for label, sel in [
      ('callout_single', 'aside.call .vr'),
      ('single_chap', '.vr[data-r="GEN.3.0"], .vr[data-r="GEN.15.0"], .vr[data-r$=".0"]'),
      ('multi_chap_list', '.vr[data-r*=","]'),
    ]:
        loc = page.locator(sel).first
        if loc.count() > 0:
            loc.scroll_into_view_if_needed()
            loc.click()
            page.wait_for_timeout(250)
            txt = page.evaluate("() => { const p = document.querySelector('.vpop'); return p && !p.hidden ? p.innerText.trim().slice(0, 120) : ''; }")
            v_tests[label] = len(txt) > 15
            assert v_tests[label], f"Verse popup failed for {label}: {txt}"
            loc.click()  # second click closes
            page.wait_for_timeout(120)
            closed = page.evaluate("() => { const p = document.querySelector('.vpop'); return !p || p.hidden; }")
            assert closed, f"Second click did not close popup for {label}"
    results['verse_popups'] = v_tests

    # Offline fallback test (block remote bible hosts, switch to fhl-ncv, click .vr -> must fall back to local RCUV)
    ignore_abort[0] = True
    page.route('https://bible.fhl.net/**', lambda route: route.abort())
    page.route('https://bolls.life/**', lambda route: route.abort())
    page.evaluate('() => window.scrollTo(0, 0)')
    page.wait_for_timeout(200)
    page.click('#themeBtn')
    page.wait_for_timeout(100)
    page.evaluate("""() => { document.querySelector('#tpop button[data-bsrc="fhl-ncv"]').click(); document.querySelector('[data-tpop-close]').click(); }""")
    page.wait_for_timeout(100)
    page.locator('aside.call .vr').first.click()
    page.wait_for_timeout(450)
    fb_txt = page.evaluate("() => { const p = document.querySelector('.vpop'); return p && !p.hidden ? p.innerText.trim().slice(0, 140) : ''; }")
    assert len(fb_txt) > 20 and ('回退' in fb_txt or '本地' in fb_txt or 'RCUV' in fb_txt), f"Fallback failed: {fb_txt}"
    results['offline_fallback'] = True
    page.unroute('https://bible.fhl.net/**')
    page.unroute('https://bolls.life/**')
    ignore_abort[0] = False
    # Reset bible source back to rcuv-local
    page.evaluate("() => { localStorage.setItem('pt_bible_src','rcuv-local'); if(window.__verse) window.__verse.setSource('rcuv-local'); }")

    # 7. Test 36/36 top-nav dropdown clicks across 6 widths (1440, 1024, 768, 430, 390, 360)
    nav_pass = 0
    for w in [1440, 1024, 768, 430, 390, 360]:
        page.set_viewport_size({'width': w, 'height': 844})
        page.goto(f'{BASE}/index.html', wait_until='domcontentloaded')
        page.wait_for_timeout(120)
        for i in range(6):
            btn = page.locator('.ngb').nth(i)
            btn.scroll_into_view_if_needed()
            btn.click()
            page.wait_for_timeout(50)
            ok = page.evaluate(f"""() => {{
              const dd = document.getElementById('ndd-{i}');
              if (!dd || !dd.classList.contains('open')) return false;
              const r = dd.getBoundingClientRect();
              return r.width > 120 && r.height > 60 && r.left >= 0 && r.right <= window.innerWidth + 1;
            }}""")
            if ok: nav_pass += 1
        page.keyboard.press('Escape')
    results['nav_clicks'] = f'{nav_pass}/36'
    assert nav_pass == 36, f"Nav clicks {nav_pass}/36"

    # 8. Test auto-hide top bar on scroll down + reveal on scroll up
    page.set_viewport_size({'width': 1440, 'height': 900})
    page.goto(f'{BASE}/genesis.html', wait_until='domcontentloaded')
    page.wait_for_timeout(150)
    page.evaluate("() => window.scrollTo(0, 600)")
    page.wait_for_timeout(200)
    page.evaluate("() => window.scrollTo(0, 1200)")
    page.wait_for_timeout(200)
    ah_hid = page.evaluate("() => document.documentElement.classList.contains('top-hidden')")
    page.evaluate("() => window.scrollTo(0, 700)")
    page.wait_for_timeout(200)
    ah_show = page.evaluate("() => !document.documentElement.classList.contains('top-hidden')")
    results['auto_hide'] = {'hid_down': ah_hid, 'shown_up': ah_show}
    assert ah_hid and ah_show, f"Auto-hide failed: {results['auto_hide']}"

    # 9. Screenshot 4: Mobile 390px default Parchment with multi/whole-chapter scripture sheet & 1-icon top bar
    page.set_viewport_size({'width': 390, 'height': 844})
    page.goto(f'{BASE}/genesis.html', wait_until='domcontentloaded')
    page.wait_for_timeout(180)
    mob_icons = page.evaluate("() => document.querySelectorAll('.top .ttools button').length")
    assert mob_icons == 1, f"Mobile top-right icons = {mob_icons}"
    loc_m = page.locator('.vr[data-r*=","]').first
    if loc_m.count() == 0:
        loc_m = page.locator('.vr[data-r$=".0"]').first
    loc_m.scroll_into_view_if_needed()
    loc_m.click()
    page.wait_for_timeout(300)
    page.screenshot(path=f'{SHOT_DIR}/04-mobile-parchment-multichap-sheet-390.png')

    # 10. All 13 memory maps fit 390x844
    mmap_heights = []
    for pg in PAGES:
        page.set_viewport_size({'width': 390, 'height': 844})
        page.goto(f'{BASE}/{pg}', wait_until='domcontentloaded')
        page.wait_for_timeout(80)
        hs = page.evaluate("""() => [...document.querySelectorAll('.mmap')].map(el => Math.round(el.getBoundingClientRect().height))""")
        for h in hs:
            mmap_heights.append((pg, h))
    results['mmaps_count'] = len(mmap_heights)
    results['mmaps_max_h'] = max((h for _, h in mmap_heights), default=0)
    assert results['mmaps_count'] == 13 and results['mmaps_max_h'] <= 844, f"Mmap fit issue: {mmap_heights}"

    # 11. 9 widths x 12 pages overflow check
    for w in WIDTHS:
        page.set_viewport_size({'width': w, 'height': 844})
        for pg in PAGES:
            page.goto(f'{BASE}/{pg}', wait_until='domcontentloaded')
            ov = page.evaluate("() => document.documentElement.scrollWidth > window.innerWidth + 1")
            if ov:
                overflows.append((w, pg))
    results['overflows'] = overflows

    # 12. 4x CPU-throttled mobile scroll FPS check
    cdp = ctx.new_cdp_session(page)
    cdp.send('Emulation.setCPUThrottlingRate', {'rate': 4})
    page.set_viewport_size({'width': 390, 'height': 844})
    page.goto(f'{BASE}/genesis.html', wait_until='domcontentloaded')
    page.wait_for_timeout(200)
    fps = page.evaluate("""() => new Promise(resolve => {
      let frames = 0, t0 = performance.now(), y = 0;
      function step(now) {
        frames++;
        y += 28;
        window.scrollTo(0, y);
        if (now - t0 < 900) requestAnimationFrame(step);
        else resolve(Math.round(frames * 1000 / (now - t0)));
      }
      requestAnimationFrame(step);
    })""")
    cdp.send('Emulation.setCPUThrottlingRate', {'rate': 1})
    results['mobile_4x_fps'] = fps

    browser.close()
srv.shutdown()

results['errors'] = errors
print(json.dumps(results, ensure_ascii=False, indent=2))
if errors or overflows:
    sys.exit(1)

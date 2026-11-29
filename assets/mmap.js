/* 图标记忆地图：模式切换 + 图块要点弹出（桌面锚定浮层 / 窄屏底栏） */
(function(){
  'use strict';
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var narrow = function(){ return matchMedia('(max-width:700px)').matches; };
  var pop = null, cur = null, lastF = null;

  function panes(root, key){
    root.querySelectorAll('.mmap-tab').forEach(function(x){
      var on = x.getAttribute('data-pane') === key;
      x.classList.toggle('on', on);
      x.setAttribute('aria-selected', on ? 'true' : 'false');
    });
    root.querySelectorAll('.mmap-pane').forEach(function(p){
      var show = p.getAttribute('data-pane') === key;
      if (show) p.removeAttribute('hidden'); else p.setAttribute('hidden', '');
      p.classList.toggle('hidden', !show);
    });
    if (!reduce) {
      root.classList.remove('in');
      requestAnimationFrame(function(){ root.classList.add('in'); });
    }
  }

  document.querySelectorAll('.mmap').forEach(function(root){
    var on = root.querySelector('.mmap-tab.on, .mmap-tab[aria-selected="true"]');
    var key = on && on.getAttribute('data-pane');
    if (key) panes(root, key);
    root.addEventListener('keydown', function(e){
      if (!e.target.classList.contains('mmap-tab')) return;
      var tabs = [].slice.call(root.querySelectorAll('.mmap-tab'));
      var i = tabs.indexOf(e.target);
      if (e.key === 'ArrowRight' || e.key === 'ArrowDown') { e.preventDefault(); tabs[(i+1)%tabs.length].focus(); tabs[(i+1)%tabs.length].click(); }
      else if (e.key === 'ArrowLeft' || e.key === 'ArrowUp') { e.preventDefault(); tabs[(i-1+tabs.length)%tabs.length].focus(); tabs[(i-1+tabs.length)%tabs.length].click(); }
      else if (e.key === 'Home') { e.preventDefault(); tabs[0].focus(); tabs[0].click(); }
      else if (e.key === 'End') { e.preventDefault(); tabs[tabs.length-1].focus(); tabs[tabs.length-1].click(); }
    });
  });

  document.addEventListener('click', function(e){
    var b = e.target.closest('.mmap-tab');
    if (b) {
      var root = b.closest('.mmap'); if (!root) return;
      panes(root, b.getAttribute('data-pane'));
      return;
    }
    var t = e.target.closest('a.icm-t, a.mmap-kw');
    if (t && t.closest('.mmap')) {
      e.preventDefault();
      if (cur === t && pop && !pop.hidden) { hide(); return; }
      show(t);
      return;
    }
    if (pop && !pop.hidden && !e.target.closest('.mmpop')) hide();
  });

  document.addEventListener('keydown', function(e){
    if (e.key === 'Escape' && pop && !pop.hidden) { hide(); }
  });

  function ensure(){
    if (pop) return pop;
    pop = document.createElement('div');
    pop.className = 'mmpop';
    pop.hidden = true;
    pop.setAttribute('role', 'dialog');
    pop.setAttribute('aria-modal', 'false');
    document.body.appendChild(pop);
    return pop;
  }

  function show(t){
    var box = ensure();
    var num = t.getAttribute('data-num') || '';
    var full = t.getAttribute('data-full') || (t.querySelector('small') && t.querySelector('small').textContent) || t.title || '';
    var sum = t.getAttribute('data-sum') || '';
    var vr = t.getAttribute('data-vr') || '';
    var href = t.getAttribute('href') || '';
    var emo = t.getAttribute('data-e') || '';
    box.innerHTML = '<div class="mh">'
      + (emo ? '<span class="e" aria-hidden="true">'+emo+'</span>' : '')
      + '<b>'+esc(num? (num+'  '+full):full)+'</b>'
      + '<button type="button" class="x" aria-label="关闭">✕</button></div>'
      + (sum ? '<p class="ms">'+esc(sum)+'</p>' : '')
      + '<div class="mf">'
      + (vr ? '<span class="vr" data-r="'+esc(vr)+'" tabindex="0">'+lab(vr)+'</span>' : '')
      + (href ? '<a class="go" href="'+esc(href)+'">前往相关段落 →</a>' : '')
      + '</div>';
    box.querySelector('.x').addEventListener('click', hide);
    cur = t; lastF = document.activeElement;
    box.hidden = false;
    place();
    box.querySelector('.x').focus();
    t.setAttribute('aria-expanded', 'true');
  }

  function hide(){
    if (!pop || pop.hidden) return;
    pop.hidden = true;
    if (cur) cur.setAttribute('aria-expanded', 'false');
    if (lastF && lastF.focus) try { lastF.focus(); } catch (e) {}
    cur = null;
  }

  function place(){
    if (!pop || pop.hidden || !cur) return;
    var sheet = narrow();
    pop.classList.toggle('is-sheet', sheet);
    if (sheet) {
      pop.style.left = ''; pop.style.top = ''; pop.style.right = ''; pop.style.bottom = '';
      return;
    }
    var r = cur.getBoundingClientRect();
    var pw = pop.offsetWidth, ph = pop.offsetHeight;
    var vw = innerWidth, vh = innerHeight;
    var x = r.left + r.width/2 - pw/2;
    var y = r.bottom + 8;
    if (y + ph > vh - 8) y = r.top - ph - 8;
    if (y < 8) y = Math.max(8, Math.min(vh - ph - 8, 8));
    x = Math.max(8, Math.min(vw - pw - 8, x));
    if (y + ph > vh - 8) y = Math.max(8, vh - ph - 8);
    pop.style.left = x + 'px';
    pop.style.top = y + 'px';
    pop.style.right = 'auto';
    pop.style.bottom = 'auto';
  }

  addEventListener('resize', function(){ if (pop && !pop.hidden) place(); }, {passive:true});
  addEventListener('scroll', function(){ if (pop && !pop.hidden && !narrow()) place(); }, {passive:true});

  function esc(s){ return String(s).replace(/[&<>"]/g, function(c){ return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]; }); }
  var BN={GEN:'创世记',EXO:'出埃及记',LEV:'利未记',NUM:'民数记',DEU:'申命记'};
  function lab(s){
    var m = String(s).match(/^(\w+)\.(\d+)\.(\d+)(?:-(\d+)\.(\d+))?$/);
    if (!m) return s;
    var n = BN[m[1]] || m[1];
    var a = n+' '+m[2]+':'+m[3];
    if (m[4]) a += (m[4]===m[2] ? '–'+m[5] : '–'+m[4]+':'+m[5]);
    return a;
  }

  /* reveal when near viewport */
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function(es){
      es.forEach(function(e){
        if (!e.isIntersecting) return;
        e.target.classList.add('in');
        io.unobserve(e.target);
      });
    }, {rootMargin:'80px 0px'});
    document.querySelectorAll('.mmap.reveal').forEach(function(x){ io.observe(x); });
  } else {
    document.querySelectorAll('.mmap.reveal').forEach(function(x){ x.classList.add('in'); });
  }
})();

(()=>{const d=document,b=d.body,H=d.documentElement,LS=localStorage;
const th=LS.getItem('p5-theme');if(th)H.dataset.theme=th;
const fs=LS.getItem('p5-fs');if(fs)H.style.setProperty('--fs',fs+'px');
const wide=()=>innerWidth>1024;
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
if(reduce)H.classList.add('rm');
if(!reduce&&matchMedia('(min-width:701px)').matches)H.classList.add('float-ok');
if(LS.getItem('p5-toc')==='off'&&wide())b.classList.add('toc-off');

const CN=['','一','二','三','四','五','六','七','八','九','十','十一','十二','十三','十四','十五','十六'];
const cn=n=>(CN[n]||String(n))+'、';
const ol=d.getElementById('tocl');
const pages=[...d.querySelectorAll('nav.pnav a')].map(a=>({href:a.getAttribute('href'),title:(a.getAttribute('title')||a.textContent||'').replace(/^[^\s]*\s/,'').trim()||a.textContent.trim(),cur:a.classList.contains('on')}));
const here=(location.pathname.split('/').pop()||'index.html');
function row(href,num,text,cls){
  const li=d.createElement('li');if(cls)li.className=cls;
  const r=d.createElement('div');r.className='row';
  const a=d.createElement('a');a.href=href;
  a.innerHTML='<span class="tx"><span class="nm"></span></span>';
  a.querySelector('.nm').textContent=num||'';
  a.querySelector('.tx').append(text);
  a.title=(num||'')+' '+text;
  r.appendChild(a);li.appendChild(r);return {li,a,r};
}
function kidsOf(li){
  let k=li.querySelector(':scope > .kids');
  if(!k){k=d.createElement('div');k.className='kids';const inn=d.createElement('ol');inn.className='in';k.appendChild(inn);li.appendChild(k)}
  return k.querySelector('.in');
}
function twisty(li,open){
  if(li.querySelector(':scope > .row > .twisty'))return;
  const t=d.createElement('button');t.className='twisty';t.type='button';t.textContent='▾';
  t.setAttribute('aria-expanded',open?'true':'false');
  t.setAttribute('aria-label',open?'折叠':'展开');
  li.querySelector('.row').insertBefore(t,li.querySelector('a'));
  li.classList.toggle('open',!!open);
  t.addEventListener('click',e=>{e.preventDefault();e.stopPropagation();
    const on=!li.classList.contains('open');li.classList.toggle('open',on);
    t.setAttribute('aria-expanded',on?'true':'false');t.setAttribute('aria-label',on?'折叠':'展开')});
}
if(ol){
  pages.forEach((p,i)=>{
    const isCur=(p.href===here)||(p.cur);
    const {li,a}=row(p.href,cn(i+1),p.title,'l1'+(isCur?' cur':''));
    if(isCur)a.classList.add('here');
    ol.appendChild(li);
    if(!isCur)return;
    const parts=[...d.querySelectorAll('main section.part')];
    parts.forEach((part,pi)=>{
      const h2=part.querySelector(':scope > h2');if(!h2)return;
      if(!h2.id)h2.id=part.id||('p'+(pi+1));
      const pnum=(i+1)+'.'+(pi+1);
      const {li:l2,a:a2}=row('#'+h2.id,pnum,h2.dataset.t||h2.textContent.trim(),'l2');
      kidsOf(li).appendChild(l2);
      const secs=[...part.querySelectorAll(':scope > section.sec')];
      const leaves=[];
      secs.forEach((sec,si)=>{
        const h3=sec.querySelector(':scope > h3');if(!h3)return;
        if(!h3.id)h3.id=sec.id||('s'+pi+'-'+si);
        const h4s=[...sec.querySelectorAll(':scope h4[id], :scope h4[data-t]')];
        h4s.forEach((h,k)=>{if(!h.id)h.id='h4-'+pi+'-'+si+'-'+k});
        if(h4s.length){
          h4s.forEach(h=>leaves.push({el:h,t:h.dataset.t||h.textContent.trim()}));
        }else{
          leaves.push({el:h3,t:h3.dataset.t||h3.textContent.trim()});
        }
      });
      leaves.forEach((lf,k)=>{
        const num=pnum+'.'+(k+1);
        const {li:l3}=row('#'+lf.el.id,num,lf.t,'l3');
        kidsOf(l2).appendChild(l3);
      });
      if(l2.querySelector('.kids'))twisty(l2,true);
    });
    if(li.querySelector('.kids'))twisty(li,true);
  });
}
const links=ol?[...ol.querySelectorAll('a')]:[];
const q=d.getElementById('tocq');
q&&q.addEventListener('input',()=>{
  const v=q.value.trim();
  ol.querySelectorAll('li').forEach(li=>{
    const hit=!v||li.querySelector(':scope > .row a')?.textContent.includes(v)||[...li.querySelectorAll('a')].some(a=>a.textContent.includes(v));
    li.style.display=hit?'':'none';
    if(v&&hit){let n=li;while(n&&n!==ol){if(n.matches&&n.matches('li'))n.classList.add('open');n=n.parentElement}}
  });
});
links.forEach(a=>a.addEventListener('click',()=>{if(!wide())b.classList.remove('toc-open')}));
const tg=()=>{if(wide()){b.classList.toggle('toc-off');LS.setItem('p5-toc',b.classList.contains('toc-off')?'off':'on')}else b.classList.toggle('toc-open')};
d.querySelectorAll('[data-a=toc]').forEach(x=>x.addEventListener('click',tg));
d.querySelector('[data-a=toc-all]')?.addEventListener('click',()=>{
  const items=[...ol.querySelectorAll('li')].filter(li=>li.querySelector(':scope > .kids'));
  const open=items.some(li=>!li.classList.contains('open'));
  items.forEach(li=>{li.classList.toggle('open',open);const t=li.querySelector(':scope > .row > .twisty');if(t){t.setAttribute('aria-expanded',open?'true':'false')}});
});
d.querySelector('.scrim')?.addEventListener('click',()=>b.classList.remove('toc-open'));

/* 目录横向拖宽 */
const MINW=200,MAXW=()=>Math.min(Math.floor(innerWidth*.8),640);
const setTocW=n=>{n=Math.round(Math.min(MAXW(),Math.max(MINW,n)));H.style.setProperty('--toc',n+'px');try{LS.setItem('p5-tocw',n)}catch(e){}return n};
const rz=d.querySelector('.toc-resizer');
if(rz){
  let startX=0,startW=0,pid=null;
  const widthNow=()=>parseFloat(getComputedStyle(H).getPropertyValue('--toc'))||300;
  const down=e=>{
    if(e.pointerType==='mouse'&&e.button!==0)return;
    e.preventDefault();
    startX=e.clientX;startW=widthNow();pid=e.pointerId;
    try{rz.setPointerCapture(pid)}catch(err){}
    b.classList.add('toc-drag');
  };
  const move=e=>{if(!b.classList.contains('toc-drag'))return;if(pid!==null&&e.pointerId!==pid)return;setTocW(startW+(e.clientX-startX))};
  const up=e=>{if(pid!==null&&e.pointerId!==pid)return;b.classList.remove('toc-drag');pid=null};
  rz.addEventListener('pointerdown',down);
  rz.addEventListener('pointermove',move);
  rz.addEventListener('pointerup',up);
  rz.addEventListener('pointercancel',up);
  rz.addEventListener('keydown',e=>{
    if(e.key==='ArrowLeft'){e.preventDefault();setTocW(widthNow()-16)}
    if(e.key==='ArrowRight'){e.preventDefault();setTocW(widthNow()+16)}
    if(e.key==='Home'){e.preventDefault();setTocW(MINW)}
    if(e.key==='End'){e.preventDefault();setTocW(MAXW())}
  });
}

d.querySelector('[data-a=theme]')?.addEventListener('click',()=>{const n=H.dataset.theme==='light'?'dark':'light';H.dataset.theme=n;LS.setItem('p5-theme',n)});
d.querySelectorAll('[data-a=fs]').forEach(x=>x.addEventListener('click',()=>{let c=parseFloat(getComputedStyle(H).getPropertyValue('--fs'))||17;c=Math.min(22,Math.max(14,c+(+x.dataset.v)));H.style.setProperty('--fs',c+'px');LS.setItem('p5-fs',c)}));

/* 滚动：进度 / 回顶 / 高亮 —— rAF + passive */
const pr=d.querySelector('.prog'),tt=d.querySelector('.totop');let tick=0;
const heads=[...d.querySelectorAll('main section.part>h2, main section.sec>h3, main h4[id]')];
let lastPart=null;
const setOpen=(li,on)=>{if(!li)return;li.classList.toggle('open',!!on);const t=li.querySelector(':scope > .row > .twisty');if(t)t.setAttribute('aria-expanded',on?'true':'false')};
const expandBranch=a=>{
  const page=a.closest('li.l1');
  const part=a.closest('li.l2')||a.closest('li.l3')&&a.closest('li.l3').closest('li.l2');
  if(page){
    ol.querySelectorAll(':scope > li.l1').forEach(li=>setOpen(li,li===page));
    page.querySelectorAll(':scope > .kids > .in > li.l2').forEach(li=>setOpen(li,li===part));
  }
  let n=a.closest('li');
  while(n&&n!==ol){if(n.matches&&n.matches('li'))setOpen(n,true);n=n.parentElement}
  if(part&&part!==lastPart){
    lastPart=part;
    const nav=ol.closest('.tocnav');
    if(nav){const nr=nav.getBoundingClientRect(),pr=part.getBoundingClientRect();nav.scrollTop+=pr.top-nr.top-8}
  }
};
const io=new IntersectionObserver(es=>{es.forEach(e=>{if(e.isIntersecting){
  const id=e.target.id;links.forEach(a=>a.classList.toggle('on',a.getAttribute('href')==='#'+id));
  const on=ol&&ol.querySelector('a.on');
  if(on){expandBranch(on);const nav=ol.closest('.tocnav')||ol;const r=on.getBoundingClientRect(),t=nav.getBoundingClientRect();if(r.top<t.top+8||r.bottom>t.bottom-8)on.scrollIntoView({block:'nearest'})}
}})},{rootMargin:'-15% 0px -75% 0px'});
heads.forEach(h=>io.observe(h));
addEventListener('scroll',()=>{if(tick)return;tick=requestAnimationFrame(()=>{tick=0;const m=H.scrollHeight-innerHeight;pr&&(pr.style.width=(m>0?scrollY/m*100:0)+'%');tt&&tt.classList.toggle('on',scrollY>600)})},{passive:true});
tt&&tt.addEventListener('click',()=>scrollTo({top:0,behavior:reduce?'auto':'smooth'}));

/* 出现动画：更少观察目标 */
if(reduce){d.querySelectorAll('.rv').forEach(x=>x.classList.add('in'))}
else{
  const rv=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');rv.unobserve(e.target)}}),{rootMargin:'0px 0px -8% 0px'});
  d.querySelectorAll('.card,.tl .it,.scene,.mapblock,.flow').forEach(x=>{x.classList.add('rv');rv.observe(x)});
  setTimeout(()=>d.querySelectorAll('.rv:not(.in)').forEach(x=>{const r=x.getBoundingClientRect();if(r.top<innerHeight)x.classList.add('in')}),60);
}

/* 翻转卡 */
d.querySelectorAll('.fc').forEach(c=>{c.tabIndex=0;const f=()=>c.classList.toggle('flip');c.addEventListener('click',f);c.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();f()}})});
d.querySelectorAll('[data-a=flipall]').forEach(x=>x.addEventListener('click',()=>{const cs=x.closest('section').querySelectorAll('.fc');const any=[...cs].some(c=>!c.classList.contains('flip'));cs.forEach(c=>c.classList.toggle('flip',any))}));
/* 测验 */
d.querySelectorAll('.quiz').forEach(Z=>{const sc=Z.querySelector('.score');let ok=0,n=0;const up=()=>sc&&(sc.innerHTML='✅ 答对 '+ok+' / 已答 '+n+' / 共 '+Z.querySelectorAll('.qz').length);up();
Z.querySelectorAll('.qz').forEach(Q=>Q.querySelectorAll('.op button').forEach(B=>B.addEventListener('click',()=>{if(Q.classList.contains('done'))return;Q.classList.add('done');n++;if(B.dataset.k==='1'){B.classList.add('ok');ok++}else{B.classList.add('no');Q.querySelector('[data-k="1"]').classList.add('ok')}up()})));
Z.querySelector('[data-a=reset]')?.addEventListener('click',()=>{ok=n=0;Z.querySelectorAll('.qz').forEach(Q=>{Q.classList.remove('done');Q.querySelectorAll('button').forEach(B=>B.classList.remove('ok','no'))});up()})});
/* 信经背诵 */
d.querySelectorAll('.creedbox').forEach(X=>{const C=X.querySelector('.creed');
X.querySelectorAll('[data-m]').forEach(B=>B.addEventListener('click',()=>{const m=B.dataset.m;
if(m==='mask'||m==='first'){const on=!C.classList.contains(m);C.classList.remove('mask','first');X.querySelectorAll('[data-m=mask],[data-m=first]').forEach(y=>y.classList.remove('on'));if(on){C.classList.add(m);B.classList.add('on')}C.querySelectorAll('.cl.show').forEach(l=>l.classList.remove('show'))}
if(m==='big'||m==='small'){let v=parseFloat(getComputedStyle(C).getPropertyValue('--cfs'))||20;v=Math.min(30,Math.max(15,v+(m==='big'?2:-2)));C.style.setProperty('--cfs',v+'px')}
if(m==='speak'){if(!('speechSynthesis' in window)){alert('此浏览器不支持朗读');return}if(speechSynthesis.speaking){speechSynthesis.cancel();B.classList.remove('on');return}
const u=new SpeechSynthesisUtterance([...C.querySelectorAll('.cl')].map(l=>l.textContent).join('。'));u.lang='zh-CN';u.rate=.9;u.onend=()=>B.classList.remove('on');B.classList.add('on');speechSynthesis.speak(u)}
if(m==='copy'){navigator.clipboard?.writeText([...C.querySelectorAll('.cl')].map(l=>l.textContent).join('\n')).then(()=>{B.textContent='✅ 已复制';setTimeout(()=>B.textContent='📋 复制全文',1500)})}}));
C.addEventListener('click',e=>{const l=e.target.closest('.cl');if(l&&C.classList.contains('mask'))l.classList.toggle('show')})});
d.querySelectorAll('[data-a=say]').forEach(B=>B.addEventListener('click',()=>{if(!('speechSynthesis' in window))return;if(speechSynthesis.speaking){speechSynthesis.cancel();return}const t=d.querySelector(B.dataset.t);if(!t)return;const u=new SpeechSynthesisUtterance(t.innerText);u.lang='zh-CN';u.rate=.95;speechSynthesis.speak(u)}));
d.querySelector('[data-a=focus]')?.addEventListener('click',e=>{b.classList.toggle('focus');e.currentTarget.classList.toggle('on')});
addEventListener('keydown',e=>{if(e.target.matches('input,textarea,select'))return;if(e.key==='t'||e.key==='T')tg();if(e.key==='Escape')b.classList.remove('toc-open')});

/* 悬停预取 */
const prefetched=new Set();
const prefetch=href=>{if(!href||prefetched.has(href)||!href.endsWith('.html'))return;prefetched.add(href);const l=d.createElement('link');l.rel='prefetch';l.href=href;d.head.appendChild(l)};
d.querySelectorAll('a[href$=".html"]').forEach(a=>{
  const go=()=>prefetch(a.getAttribute('href'));
  a.addEventListener('pointerenter',go,{passive:true});
  a.addEventListener('focus',go);
});

/* ===== 地图页卡 ===== */
d.querySelectorAll('.maptabs').forEach(box=>{
  const btns=[...box.querySelectorAll('.tabbar button')];
  const panes=[...box.querySelectorAll('.tabp')];
  btns.forEach(btn=>btn.addEventListener('click',()=>{
    btns.forEach(b=>b.classList.toggle('on',b===btn));
    panes.forEach(p=>p.classList.toggle('on',p.dataset.tab===btn.dataset.tab));
    if(btn.dataset.tab==='live'){const lb=box.querySelector('.livebox');if(lb)initLive(lb)}
  }));
});

/* ===== 点击播放视频 ===== */
d.querySelectorAll('.yt').forEach(fig=>{
  const btn=fig.querySelector('.ytbtn');if(!btn)return;
  btn.addEventListener('click',()=>{
    const id=fig.dataset.yt;if(!id)return;
    const f=d.createElement('iframe');
    f.src='https://www.youtube-nocookie.com/embed/'+id+'?autoplay=1&rel=0';
    f.allow='accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share';
    f.allowFullscreen=true;f.title=btn.getAttribute('aria-label')||'视频';
    btn.replaceWith(f);
  });
});

/* ===== Leaflet 懒加载 + 多源底图 + 自动换源 ===== */
let leafletP=null;
function loadLeaflet(){
  if(window.L)return Promise.resolve();
  if(leafletP)return leafletP;
  leafletP=new Promise((res,rej)=>{
    const css=d.createElement('link');css.rel='stylesheet';css.href='assets/vendor/leaflet/leaflet.css';
    const js=d.createElement('script');js.src='assets/vendor/leaflet/leaflet.js';js.onload=()=>res();js.onerror=rej;
    d.head.append(css);d.body.append(js);
  });
  return leafletP;
}
const COL={gold:'#f5c451',rose:'#ff6b8b',vio:'#a78bfa',teal:'#2dd4bf',green:'#4ade80',blue:'#60a5fa',amb:'#fbbf24',orange:'#fb923c',pink:'#f472b6',red:'#f87171',purple:'#a78bfa',gray:'#94a3b8'};
function initLive(box){
  if(box.dataset.ready==='1'||box.dataset.busy==='1'){
    if(box._map)setTimeout(()=>box._map.invalidateSize(),80);
    return;
  }
  box.dataset.busy='1';
  const stat=box.querySelector('.livestat');
  const pane=box.querySelector('.livepane');
  const sel=box.querySelector('.tilesel');
  let data={}, tiles=[];
  try{data=JSON.parse(box.dataset.live||'{}');tiles=JSON.parse(box.dataset.tiles||'[]')}catch(e){stat&&(stat.textContent='地图数据无法解析');return}
  const pick=id=>tiles.find(t=>t.id===id)||tiles[0];
  loadLeaflet().then(()=>{
    const L=window.L;
    L.Icon.Default.imagePath='assets/vendor/leaflet/images/';
    const map=L.map(pane,{scrollWheelZoom:false,attributionControl:true});
    box._map=map;
    if(data.bounds) map.fitBounds(data.bounds,{padding:[16,16],maxZoom:data.zoom||8});
    else map.setView(data.center||[31.5,35.2],data.zoom||7);
    let layer=null, srcIdx=tiles.findIndex(t=>t.id===sel.value); if(srcIdx<0)srcIdx=0;
    let fail=0, switching=false;
    const setSrc=(i,reason)=>{
      if(!tiles.length)return;
      i=((i%tiles.length)+tiles.length)%tiles.length;
      srcIdx=i; const t=tiles[i];
      if(sel&&sel.value!==t.id)sel.value=t.id;
      if(layer) map.removeLayer(layer);
      const opts={attribution:t.attr||'',maxZoom:19};
      if(t.sub)opts.subdomains=t.sub;
      layer=L.tileLayer(t.url,opts);
      fail=0; switching=false;
      layer.on('tileerror',()=>{
        fail++;
        if(!switching&&fail>=4){switching=true;const n=(srcIdx+1)%tiles.length;
          stat&&(stat.textContent='「'+(tiles[srcIdx].name)+'」加载失败，正在切换「'+tiles[n].name+'」…');
          setSrc(n,'fallback')}
      });
      layer.on('load',()=>{stat&&(stat.textContent='当前底图：'+t.name+(reason==='fallback'?'（已自动换源）':'')+' · 可在菜单中切换')});
      layer.addTo(map);
    };
    setSrc(srcIdx);
    sel&&sel.addEventListener('change',()=>setSrc(tiles.findIndex(t=>t.id===sel.value)));
    (data.routes||[]).forEach(r=>{
      const c=COL[r.c]||r.c||'#f5c451';
      L.polyline(r.pts,{color:c,weight:r.dash?2.5:3.5,dashArray:r.dash?'7 6':'',opacity:.9}).addTo(map);
    });
    (data.markers||[]).forEach(m=>{
      const c=COL[m.c]||'#60a5fa';
      const icon=L.divIcon({className:'',html:`<div style="width:${m.hl?16:12}px;height:${m.hl?16:12}px;border-radius:50%;background:${c};border:2px solid #fff;box-shadow:0 0 0 2px ${c}"></div>`,iconSize:[16,16],iconAnchor:[8,8]});
      const html=`<b>${m.n}</b> ${m.en?('<i>'+m.en+'</i>'):''}<br>${m.y||''}<br>${m.t||''}`;
      L.marker([m.lat,m.lon],{icon}).addTo(map).bindPopup(html);
    });
    box.dataset.ready='1';box.dataset.busy='0';
    setTimeout(()=>map.invalidateSize(),120);
  }).catch(()=>{box.dataset.busy='0';stat&&(stat.textContent='实时地图库未能加载。请改看离线示意图或地理底图。')});
}
const liveIO=new IntersectionObserver(es=>{es.forEach(e=>{if(e.isIntersecting){const tab=e.target.closest('.tabp');if(!tab||tab.classList.contains('on')) initLive(e.target);liveIO.unobserve(e.target)}})},{rootMargin:'80px'});
d.querySelectorAll('.livebox').forEach(x=>liveIO.observe(x));
})();

/* ===== v6: 打印前自动展开 details ===== */
(() => {
  let openedForPrint = [];
  addEventListener('beforeprint', () => {
    openedForPrint = [];
    document.querySelectorAll('details:not([open])').forEach(el => {
      el.setAttribute('open', '');
      openedForPrint.push(el);
    });
  });
  addEventListener('afterprint', () => {
    openedForPrint.forEach(el => el.removeAttribute('open'));
    openedForPrint = [];
  });
})();

/* ===== v6: 跳转目标高亮脉冲 ===== */
(() => {
  function pulseHash() {
    const id = decodeURIComponent((location.hash || '').slice(1));
    if (!id) return;
    const el = document.getElementById(id);
    if (!el) return;
    const jump = () => {
      const y = el.getBoundingClientRect().top + window.scrollY - 74;
      window.scrollTo({ top: Math.max(0, y), behavior: 'auto' });
    };
    jump();
    setTimeout(() => {
      jump();
      el.classList.remove('jump-hl');
      void el.offsetWidth;
      el.classList.add('jump-hl');
      setTimeout(() => el.classList.remove('jump-hl'), 2000);
    }, 80);
  }
  addEventListener('hashchange', pulseHash);
  if (location.hash) {
    if (document.readyState === 'complete') setTimeout(pulseHash, 80);
    else addEventListener('load', () => setTimeout(pulseHash, 80));
  }
})();

/* ===== v6: 页内可缩放示意图灯箱 (支持缩放、滚轮、拖动、双指捏合) ===== */
(() => {
  const lb = document.getElementById('svg-lb');
  if (!lb) return;
  const stage = document.getElementById('svg-lb-stage');
  const inner = document.getElementById('svg-lb-inner');
  const titleEl = document.getElementById('svg-lb-title');
  const pctEl = document.getElementById('svg-lb-pct');
  let scale = 1, tx = 0, ty = 0;
  let dragging = false, sx = 0, sy = 0, stx = 0, sty = 0;
  let pinchDist = 0, pinchScale = 1;

  function apply() {
    scale = Math.max(0.75, Math.min(5, scale));
    inner.style.transform = 'translate3d(' + tx + 'px,' + ty + 'px,0) scale(' + scale + ')';
    pctEl.textContent = Math.round(scale * 100) + '%';
  }
  function reset() { scale = 1; tx = 0; ty = 0; apply(); }
  function openSvg(svgEl, title) {
    if (!svgEl) return;
    inner.innerHTML = '';
    const clone = svgEl.cloneNode(true);
    clone.removeAttribute('style');
    inner.appendChild(clone);
    titleEl.textContent = title || svgEl.getAttribute('aria-label') || '示意图放大查看';
    lb.hidden = false;
    document.body.style.overflow = 'hidden';
    reset();
    // On narrow phones, start slightly zoomed in (1.35x) so labels are immediately crisp
    if (innerWidth <= 480) { scale = 1.45; apply(); }
  }
  function closeLb() {
    lb.hidden = true;
    document.body.style.overflow = '';
    inner.innerHTML = '';
  }

  lb.addEventListener('click', e => {
    const btn = e.target.closest('[data-lb]');
    if (!btn) { if (e.target === lb) closeLb(); return; }
    const a = btn.dataset.lb;
    if (a === 'close') closeLb();
    else if (a === 'in') { scale *= 1.28; apply(); }
    else if (a === 'out') { scale /= 1.28; apply(); }
    else if (a === 'reset') reset();
  });
  stage.addEventListener('wheel', e => {
    e.preventDefault();
    scale *= (e.deltaY < 0 ? 1.15 : 0.87);
    apply();
  }, { passive: false });
  stage.addEventListener('pointerdown', e => {
    if (e.pointerType === 'touch') return;
    dragging = true; sx = e.clientX; sy = e.clientY; stx = tx; sty = ty;
    stage.setPointerCapture(e.pointerId);
  });
  stage.addEventListener('pointermove', e => {
    if (!dragging) return;
    tx = stx + (e.clientX - sx); ty = sty + (e.clientY - sy);
    apply();
  });
  stage.addEventListener('pointerup', () => { dragging = false; });
  stage.addEventListener('touchstart', e => {
    if (e.touches.length === 1) {
      dragging = true; sx = e.touches[0].clientX; sy = e.touches[0].clientY; stx = tx; sty = ty;
    } else if (e.touches.length === 2) {
      dragging = false;
      pinchDist = Math.hypot(e.touches[0].clientX - e.touches[1].clientX, e.touches[0].clientY - e.touches[1].clientY);
      pinchScale = scale;
    }
  }, { passive: true });
  stage.addEventListener('touchmove', e => {
    if (e.touches.length === 1 && dragging) {
      e.preventDefault();
      tx = stx + (e.touches[0].clientX - sx); ty = sty + (e.touches[0].clientY - sy);
      apply();
    } else if (e.touches.length === 2 && pinchDist > 0) {
      e.preventDefault();
      const d = Math.hypot(e.touches[0].clientX - e.touches[1].clientX, e.touches[0].clientY - e.touches[1].clientY);
      scale = pinchScale * (d / pinchDist);
      apply();
    }
  }, { passive: false });
  stage.addEventListener('touchend', () => { dragging = false; pinchDist = 0; }, { passive: true });
  addEventListener('keydown', e => { if (e.key === 'Escape' && !lb.hidden) closeLb(); });

  document.addEventListener('click', e => {
    const zb = e.target.closest('.zoom-btn');
    if (zb) {
      e.preventDefault();
      const box = zb.closest('.tabp, .scene, .vis-svg, .map, figure, .mapblock');
      const svg = box && box.querySelector('svg');
      const cap = box && (box.querySelector('figcaption')?.textContent || box.closest('.mapblock')?.querySelector('.mh')?.textContent);
      if (svg) openSvg(svg, cap);
      return;
    }
    const svg = e.target.closest('.scene svg, .map svg, .vis-svg svg');
    if (svg && !e.target.closest('a') && !svg.closest('#svg-lb')) {
      const fig = svg.closest('figure, .vis-svg, .mapblock');
      const cap = fig && (fig.querySelector('figcaption')?.textContent || fig.querySelector('.mh')?.textContent);
      openSvg(svg, cap);
    }
  });
  window.__svgLb = { open: openSvg, close: closeLb };
})();

/* ===== v6: 全站搜索 (懒加载 assets/data/search.json) ===== */
(() => {
  const modal = document.getElementById('srch-modal');
  const inp = document.getElementById('srch-in');
  const res = document.getElementById('srch-res');
  const meta = document.getElementById('srch-meta');
  if (!modal || !inp || !res) return;
  let idx = null, loading = false, active = 0;

  function loadIdx() {
    if (idx) return Promise.resolve(idx);
    if (loading) return loading;
    loading = fetch('assets/data/search.json').then(r => r.json()).then(d => { idx = d; return d; }).catch(() => { idx = []; return []; });
    return loading;
  }
  function escH(s) { return String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c])); }
  function hl(s, q) {
    if (!q) return escH(s);
    const re = new RegExp('(' + q.replace(/[.*+?^$()|[\]\\]/g, '\\$&') + ')', 'gi');
    return escH(s).replace(re, '<mark>$1</mark>');
  }
  function render(q) {
    if (!idx) return;
    const raw = q.trim();
    if (!raw) {
      meta.textContent = '已索引 ' + idx.length + ' 条全站内容（12 页、187 章导读、术语表与信经）';
      res.innerHTML = '';
      return;
    }
    const terms = raw.toLowerCase().split(/\s+/).filter(Boolean);
    const hits = [];
    for (const it of idx) {
      const hay = (it.t + ' ' + (it.s || '') + ' ' + (it.k || '') + ' ' + (it.p || '')).toLowerCase();
      let ok = true, score = 0;
      for (const tm of terms) {
        const i = hay.indexOf(tm);
        if (i < 0) { ok = false; break; }
        if (it.t.toLowerCase().includes(tm)) score += 10;
        else score += 2;
      }
      if (ok) hits.push({ it, score });
    }
    hits.sort((a, b) => b.score - a.score);
    const top = hits.slice(0, 40);
    meta.textContent = '找到 ' + hits.length + ' 条匹配' + (hits.length > 40 ? '（显示前 40 条）' : '');
    active = 0;
    if (!top.length) {
      res.innerHTML = '<div style="padding:18px;text-align:center;color:var(--mut)">未找到匹配结果，试试更短的关键词（如「他玛」「赎罪日」「hesed」「约柜」）</div>';
      return;
    }
    res.innerHTML = top.map((h, i) => {
      const it = h.it;
      return '<a class="srch-item' + (i === 0 ? ' on' : '') + '" href="' + escH(it.u) + '" role="option">'
        + '<div class="st"><span class="sb">' + escH(it.k || '内容') + '</span><span>' + hl(it.t, raw) + '</span><span class="sp">' + escH(it.p || '') + '</span></div>'
        + (it.s ? '<div class="se">' + hl(it.s, raw) + '</div>' : '')
        + '</a>';
    }).join('');
  }
  function openSearch() {
    modal.hidden = false;
    document.body.style.overflow = 'hidden';
    loadIdx().then(() => render(inp.value));
    setTimeout(() => inp.focus(), 20);
  }
  function closeSearch() {
    modal.hidden = true;
    document.body.style.overflow = '';
  }
  document.querySelectorAll('[data-a="search"]').forEach(b => b.addEventListener('click', openSearch));
  modal.addEventListener('click', e => {
    if (e.target === modal || e.target.closest('[data-srch-close]')) closeSearch();
    else if (e.target.closest('.srch-item')) closeSearch();
  });
  inp.addEventListener('input', () => render(inp.value));
  inp.addEventListener('keydown', e => {
    const items = [...res.querySelectorAll('.srch-item')];
    if (e.key === 'Escape') { closeSearch(); return; }
    if (!items.length) return;
    if (e.key === 'ArrowDown') { e.preventDefault(); active = (active + 1) % items.length; }
    else if (e.key === 'ArrowUp') { e.preventDefault(); active = (active - 1 + items.length) % items.length; }
    else if (e.key === 'Enter') { e.preventDefault(); items[active].click(); return; }
    else return;
    items.forEach((el, i) => el.classList.toggle('on', i === active));
    items[active].scrollIntoView({ block: 'nearest' });
  });
  addEventListener('keydown', e => {
    if (e.target.matches('input,textarea,select')) return;
    if (e.key === '/' || ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === 'k')) {
      e.preventDefault(); openSearch();
    }
  });
  /* 术语表页内筛选 */
  const gq = document.getElementById('gloss-q');
  if (gq) {
    gq.addEventListener('input', () => {
      const v = gq.value.trim().toLowerCase();
      document.querySelectorAll('.gloss-card').forEach(c => {
        c.style.display = (!v || c.textContent.toLowerCase().includes(v)) ? '' : 'none';
      });
    });
  }
})();

(()=>{const d=document,b=d.body,H=d.documentElement,LS=localStorage;
const VALID_TH=/^(parchment|light|ivory|forest|sumi|celadon|blossom|linen|dark|grape|ocean|pine|walnut|slate|obsidian|hc)$/;const th=LS.getItem('pt_theme');H.dataset.theme=VALID_TH.test(th||'')?th:'parchment';
const fs=LS.getItem('p5-fs');if(fs)H.style.setProperty('--fs',fs+'px');
const wide=()=>innerWidth>1024;
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
if(reduce)H.classList.add('rm');
if(!reduce&&matchMedia('(min-width:701px)').matches)H.classList.add('float-ok');
if(LS.getItem('p5-toc')==='off'&&wide())b.classList.add('toc-off');

/* ===== v8.1 顶栏：Body-Portal 分组下拉导航 + 8套主题 + 10+1套语义标记（彻底根除 Safari/iOS 裁切） ===== */
const ddMap=new Map();
const ngs=[...d.querySelectorAll('.ng')];
ngs.forEach(g=>{
  const dd=g.querySelector('.ndd');
  if(dd){d.body.appendChild(dd);ddMap.set(g,dd);}
});
const themeBtn=d.getElementById('themeBtn');
const tpop=d.getElementById('tpop');
if(tpop)d.body.appendChild(tpop);

let openNgEl=null;
function placeDd(g){
  const btn=g.querySelector('.ngb'),dd=ddMap.get(g);
  if(!btn||!dd)return;
  const r=btn.getBoundingClientRect();
  const w=Math.min(320,innerWidth-16);
  const x=Math.max(8,Math.min(r.left,innerWidth-w-8));
  const y=Math.max(46,Math.round(r.bottom+6));
  dd.style.setProperty('--ddx',Math.round(x)+'px');
  dd.style.setProperty('--ddy',y+'px');
}
function placeTpop(){
  if(!themeBtn||!tpop)return;
  const r=themeBtn.getBoundingClientRect();
  const y=Math.max(46,Math.round(r.bottom+6));
  const rightGap=Math.max(8,Math.round(innerWidth-r.right));
  tpop.style.setProperty('--tpy',y+'px');
  tpop.style.setProperty('--tpr',rightGap+'px');
}
const closeMenus=(except)=>{
  ngs.forEach(g=>{
    if(g!==except){
      g.classList.remove('open');
      g.querySelector('.ngb')?.setAttribute('aria-expanded','false');
      ddMap.get(g)?.classList.remove('open');
    }
  });
  if(except!==openNgEl)openNgEl=null;
  if(tpop&&except!==tpop){
    tpop.classList.remove('open');
    themeBtn?.setAttribute('aria-expanded','false');
  }
};
ngs.forEach(g=>{
  const btn=g.querySelector('.ngb'),dd=ddMap.get(g);
  if(!btn||!dd)return;
  btn.addEventListener('click',e=>{
    e.preventDefault();
    e.stopPropagation();
    const willOpen=!dd.classList.contains('open');
    closeMenus(willOpen?g:null);
    if(willOpen){
      H.classList.remove('top-hidden');
      placeDd(g);
      g.classList.add('open');
      dd.classList.add('open');
      btn.setAttribute('aria-expanded','true');
      openNgEl=g;
    }else{
      openNgEl=null;
    }
  });
  dd.addEventListener('click',e=>{
    if(e.target.closest('a'))closeMenus();
    else e.stopPropagation();
  });
});

const THEME_BG={parchment:'#f5ecd8',light:'#f6f3ec',ivory:'#fbf8f1',forest:'#e9f5ee',sumi:'#f3f1eb',celadon:'#edf4f5',blossom:'#faf1f3',linen:'#f0eee9',dark:'#070b1a',grape:'#140c22',ocean:'#071926',pine:'#0b1915',walnut:'#1a130e',slate:'#121822',obsidian:'#0e0d0b',hc:'#090908'};
function syncThemeUI(){
  const cur=H.dataset.theme||'parchment';
  tpop&&tpop.querySelectorAll('button[data-theme]').forEach(btn=>btn.classList.toggle('on',btn.dataset.theme===cur));
  const m=d.querySelector('meta[name=theme-color]');
  if(m)m.content=THEME_BG[cur]||'#f5ecd8';
}
syncThemeUI();
themeBtn&&themeBtn.addEventListener('click',e=>{
  e.preventDefault();
  e.stopPropagation();
  if(!tpop)return;
  const willOpen=!tpop.classList.contains('open');
  closeMenus(willOpen?tpop:null);
  if(willOpen){
    H.classList.remove('top-hidden');
    placeTpop();
    tpop.classList.add('open');
    themeBtn.setAttribute('aria-expanded','true');
  }
});

const MK_LIST=['pastel','ink','pill','editorial','pen','typo','flash','rubric','pulpit','card','line','glow','off'];
const MK_NAME={pastel:'🌸 清雅水彩',ink:'🖋️ 彩色钢笔',pill:'💊 结构胶囊',editorial:'📰 双色底纹',pen:'✏️ 手账划线',typo:'🔠 层级缩放',flash:'⚡ 闪记层次',rubric:'📜 古典朱批',pulpit:'🏛️ 讲台大纲',card:'🏷️ 彩虹标签',line:'📏 线条秩序',glow:'✨ 柔雾微光',off:'🧽 纯净无标'};
const MPAL_LIST=['reformed','forest','warm','jewel','morandi','celadon','ocean','blossom','autumn','royal','inkmono','vivid'];
const MPAL_NAME={reformed:'📜 经典书卷',forest:'🌿 清新森系',warm:'☀️ 暖阳琥珀',jewel:'💎 宝石典雅',morandi:'🎨 莫兰迪雅色',celadon:'🏺 宋瓷青釉',ocean:'🌊 深海蔚蓝',blossom:'🌸 晚霞樱红',autumn:'🍁 秋叶枫金',royal:'👑 皇室紫金',inkmono:'🖋️ 极简雅墨',vivid:'⚡ 鲜明速背'};
let toastTimer=0;
function showToast(msg){
  const el=d.getElementById('toast');if(!el)return;
  el.textContent=msg;el.classList.add('show');
  clearTimeout(toastTimer);
  toastTimer=setTimeout(()=>el.classList.remove('show'),1700);
}
function syncMksUI(){
  const cur=MK_LIST.includes(H.dataset.mks)?H.dataset.mks:'pastel';
  H.dataset.mks=cur;
  tpop&&tpop.querySelectorAll('button[data-mks]').forEach(btn=>btn.classList.toggle('on',btn.dataset.mks===cur));
}
function setMks(m,say){
  if(!MK_LIST.includes(m))m='pastel';
  H.dataset.mks=m;
  try{LS.setItem('p5-mks',m)}catch(_){}
  syncMksUI();
  if(say)showToast('🖍️ 语义标记：'+MK_NAME[m]);
}
syncMksUI();
/* ===== v10: 12 套独立标记配色 + 阅读辅助（字号/行距/护眼暖光/专注聚焦/恢复默认） ===== */
function syncMpalUI(){
  const cur=MPAL_LIST.includes(H.dataset.mpal)?H.dataset.mpal:'reformed';
  H.dataset.mpal=cur;
  tpop&&tpop.querySelectorAll('button[data-mpal]').forEach(btn=>btn.classList.toggle('on',btn.dataset.mpal===cur));
}
function setMpal(p,say){
  if(!MPAL_LIST.includes(p))p='reformed';
  H.dataset.mpal=p;
  try{LS.setItem('p5-mpal',p)}catch(_){}
  syncMpalUI();
  if(say)showToast('🌈 标记配色：'+MPAL_NAME[p]);
}
syncMpalUI();

function syncReadAidsUI(){
  const fsc=(()=>{try{const v=LS.getItem('p5-fscale');return /^(92|100|110|120)$/.test(v||'')?v:'100';}catch(_){return '100';}})();
  const lh=(()=>{try{const v=LS.getItem('p5-lh');return /^(1\.65|1\.85|2\.08)$/.test(v||'')?v:'1.85';}catch(_){return '1.85';}})();
  const wm=(()=>{try{const v=LS.getItem('p5-warm');return /^(0|1|2)$/.test(v||'')?v:'0';}catch(_){return '0';}})();
  const fc=(()=>{try{return LS.getItem('p5-focus')==='1'?'1':'0';}catch(_){return '0';}})();
  const ms=(()=>{try{return LS.getItem('p5-measure')==='focus'?'focus':'wide';}catch(_){return 'wide';}})();
  H.style.setProperty('--fs',(17*(+fsc)/100).toFixed(2)+'px');
  H.style.setProperty('--lh',lh);
  if(wm==='0')delete H.dataset.warm;else H.dataset.warm=wm;
  if(fc==='1')H.dataset.focus='on';else delete H.dataset.focus;
  if(ms==='focus')H.dataset.measure='focus';else delete H.dataset.measure;
  if(!tpop)return;
  tpop.querySelectorAll('button[data-fscale]').forEach(b=>b.classList.toggle('on',b.dataset.fscale===fsc));
  tpop.querySelectorAll('button[data-lh]').forEach(b=>b.classList.toggle('on',b.dataset.lh===lh));
  tpop.querySelectorAll('button[data-warm]').forEach(b=>b.classList.toggle('on',b.dataset.warm===wm));
  tpop.querySelectorAll('button[data-focus]').forEach(b=>b.classList.toggle('on',b.dataset.focus===fc));
  tpop.querySelectorAll('button[data-measure]').forEach(b=>b.classList.toggle('on',b.dataset.measure===ms));
}
syncReadAidsUI();
(function(){if(!tpop)return;try{const tn=LS.getItem('p5-tptab');if(/^(theme|mark|bible|aids)$/.test(tn||'')){tpop.querySelectorAll('button[data-tptab]').forEach(b=>{const on=b.dataset.tptab===tn;b.classList.toggle('on',on);b.setAttribute('aria-selected',on?'true':'false');});tpop.querySelectorAll('.tp-pane').forEach(p=>p.classList.toggle('on',p.dataset.tppane===tn));}}catch(_){}})();
d.addEventListener('click',e=>{
  if(H.dataset.focus!=='on')return;
  const blk=e.target.closest('main p, main li, main .ch-card, main .card, main .cq, main blockquote');
  if(!blk)return;
  d.querySelectorAll('.focus-hit').forEach(el=>el.classList.remove('focus-hit'));
  blk.classList.add('focus-hit');
});

/* ===== v9: 圣经来源切换 + 顶部导航自动隐藏 + 快捷功能统一收纳进 #tpop ===== */
const BSRC_NAME={'rcuv-local':'和合本修订版 2010 · 本地','fhl-rcuv':'和合本修订版 2010 · 信望爱','fhl-cuv':'和合本 CUV · 信望爱','bolls-cunps':'新标点和合本 CUNP · Bolls','fhl-ncv':'圣经新译本 NCV · 信望爱','fhl-csb':'中文标准译本 CSB · 信望爱'};
function getBibleSrc(){
  try{let s=LS.getItem('pt_bible_src');if(s==='bolls-cuv')s='bolls-cunps';if(s&&BSRC_NAME[s])return s;}catch(_){}
  return 'rcuv-local';
}
function syncBibleSrcUI(){
  const cur=getBibleSrc();
  tpop&&tpop.querySelectorAll('button[data-bsrc]').forEach(btn=>btn.classList.toggle('on',btn.dataset.bsrc===cur));
}
syncBibleSrcUI();

let autoHide=(()=>{try{return LS.getItem('pt_autohide')!=='0';}catch(_){return true;}})();
const autoHideBtn=d.getElementById('autoHideBtn');
const autoHideState=d.getElementById('autoHideState');
function syncAutoHideUI(){
  if(autoHideBtn){
    autoHideBtn.classList.toggle('on',autoHide);
    autoHideBtn.setAttribute('aria-checked',autoHide?'true':'false');
  }
  if(autoHideState)autoHideState.textContent=autoHide?'自动隐藏':'常驻固定';
  if(!autoHide)H.classList.remove('top-hidden');
}
syncAutoHideUI();

function isOverlayOpen(){
  if(openNgEl)return true;
  if(tpop&&tpop.classList.contains('open'))return true;
  const sm=d.getElementById('srch-modal');
  if(sm&&!sm.hidden)return true;
  if(b.classList.contains('toc-mob'))return true;
  return false;
}

let ahLastY=scrollY,ahAcc=0,ahRaf=0;
addEventListener('scroll',()=>{
  if(ahRaf)return;
  ahRaf=requestAnimationFrame(()=>{
    ahRaf=0;
    const y=scrollY;
    const dy=y-ahLastY;
    ahLastY=y;
    if(!autoHide||isOverlayOpen()){
      H.classList.remove('top-hidden');
      ahAcc=0;
      return;
    }
    if(y<48){
      H.classList.remove('top-hidden');
      ahAcc=0;
      return;
    }
    if((dy>0&&ahAcc<0)||(dy<0&&ahAcc>0))ahAcc=0;
    ahAcc+=dy;
    if(ahAcc<-6){
      H.classList.remove('top-hidden');
      ahAcc=0;
    }else if(y>72&&ahAcc>8){
      H.classList.add('top-hidden');
      ahAcc=0;
    }
  });
},{passive:true});

d.addEventListener('pointermove',e=>{
  if(e.pointerType==='mouse'&&e.clientY<=24&&H.classList.contains('top-hidden')){
    H.classList.remove('top-hidden');
  }
},{passive:true});

tpop&&tpop.addEventListener('click',e=>{
  e.stopPropagation();
  if(e.target.closest('[data-a="search"]')){
    closeMenus();
    if(window.__openSearch)window.__openSearch();
    return;
  }
  if(e.target.closest('#autoHideBtn')){
    autoHide=!autoHide;
    try{LS.setItem('pt_autohide',autoHide?'1':'0')}catch(_){}
    syncAutoHideUI();
    showToast(autoHide?'🧭 顶部导航：向下滚动自动隐藏':'🧭 顶部导航：已设为常驻固定');
    return;
  }
  const bsBtn=e.target.closest('button[data-bsrc]');
  if(bsBtn){
    const id=bsBtn.dataset.bsrc;
    try{LS.setItem('pt_bible_src',id)}catch(_){}
    if(window.__verse&&window.__verse.setSource)window.__verse.setSource(id);
    syncBibleSrcUI();
    showToast('📖 圣经来源：'+(BSRC_NAME[id]||id));
    return;
  }
  const thBtn=e.target.closest('button[data-theme]');
  if(thBtn){
    H.dataset.theme=thBtn.dataset.theme;
    try{LS.setItem('pt_theme',thBtn.dataset.theme)}catch(_){}
    syncThemeUI();
    showToast('🎨 主题：'+thBtn.getAttribute('aria-label'));
    return;
  }
  if(e.target.closest('[data-tpop-close]')){closeMenus();return;}
  const fscBtn=e.target.closest('button[data-fscale]');
  if(fscBtn){try{LS.setItem('p5-fscale',fscBtn.dataset.fscale)}catch(_){}syncReadAidsUI();showToast('🔤 字号已调整');return;}
  const lhBtn=e.target.closest('button[data-lh]');
  if(lhBtn){try{LS.setItem('p5-lh',lhBtn.dataset.lh)}catch(_){}syncReadAidsUI();showToast('↕️ 行距已调整');return;}
  const wmBtn=e.target.closest('button[data-warm]');
  if(wmBtn){try{LS.setItem('p5-warm',wmBtn.dataset.warm)}catch(_){}syncReadAidsUI();showToast('🕯️ 护眼暖光：'+wmBtn.textContent);return;}
  const tabBtn=e.target.closest('button[data-tptab]');
  if(tabBtn&&tpop){
    const tn=tabBtn.dataset.tptab;
    tpop.querySelectorAll('button[data-tptab]').forEach(b=>{const on=b.dataset.tptab===tn;b.classList.toggle('on',on);b.setAttribute('aria-selected',on?'true':'false');});
    tpop.querySelectorAll('.tp-pane').forEach(p=>p.classList.toggle('on',p.dataset.tppane===tn));
    try{LS.setItem('p5-tptab',tn);}catch(_){}
    return;
  }
  const msBtn=e.target.closest('button[data-measure]');
  if(msBtn){try{LS.setItem('p5-measure',msBtn.dataset.measure)}catch(_){}syncReadAidsUI();showToast(msBtn.dataset.measure==='focus'?'📐 阅读版宽：适中聚拢':'📐 阅读版宽：100% 全宽');return;}
  const fcBtn=e.target.closest('button[data-focus]');
  if(fcBtn){try{LS.setItem('p5-focus',fcBtn.dataset.focus)}catch(_){}syncReadAidsUI();showToast(fcBtn.dataset.focus==='1'?'🎯 已开启专注聚焦模式':'🎯 已关闭专注聚焦');return;}
  if(e.target.closest('#resetAllBtn')){
    try{['pt_theme','p5-mks','p5-mpal','p5-fscale','p5-lh','p5-warm','p5-focus','p5-measure','p5-tptab','pt_bible_src','pt_autohide','p5-fs'].forEach(k=>LS.removeItem(k));}catch(_){}
    H.dataset.theme='parchment';H.dataset.mks='pastel';H.dataset.mpal='reformed';
    autoHide=true;
    if(window.__verse&&window.__verse.setSource)window.__verse.setSource('rcuv-local');
    syncThemeUI();syncMksUI();syncMpalUI();syncBibleSrcUI();syncAutoHideUI();syncReadAidsUI();
    showToast('↺ 已恢复默认设置（羊皮纸）');
    return;
  }
  const mpBtn=e.target.closest('button[data-mpal]');
  if(mpBtn){setMpal(mpBtn.dataset.mpal,true);return;}
  const mkBtn=e.target.closest('button[data-mks]');
  if(mkBtn){
    setMks(mkBtn.dataset.mks,true);
    return;
  }
});
d.addEventListener('click',()=>closeMenus());
addEventListener('keydown',e=>{
  if(e.key==='Escape')closeMenus();
  if(e.target.matches('input,textarea,select')||e.metaKey||e.ctrlKey||e.altKey)return;
  if(e.key==='m'||e.key==='M'){
    e.preventDefault();
    const cur=MK_LIST.indexOf(H.dataset.mks);
    setMks(MK_LIST[(cur+1)%MK_LIST.length],true);
  }
});
addEventListener('resize',()=>{if(openNgEl)placeDd(openNgEl);if(tpop?.classList.contains('open'))placeTpop();},{passive:true});

/* 字体缩放 */
d.querySelectorAll('[data-a=fs]').forEach(btn=>btn.addEventListener('click',()=>{
  const cur=parseFloat(getComputedStyle(H).getPropertyValue('--fs'))||17;
  const nxt=Math.max(14,Math.min(22,cur+(+btn.dataset.v||0)));
  H.style.setProperty('--fs',nxt+'px');
  try{LS.setItem('p5-fs',String(nxt))}catch(_){}
}));

/* 浮动快捷导航 FAB */
const fab=d.getElementById('fab');
if(fab){
  const ft=fab.querySelector('.fabt');
  ft&&ft.addEventListener('click',e=>{
    e.stopPropagation();
    const on=fab.classList.toggle('open');
    ft.setAttribute('aria-expanded',on?'true':'false');
  });
  d.addEventListener('click',e=>{if(!e.target.closest('#fab')&&fab.classList.contains('open')){fab.classList.remove('open');ft?.setAttribute('aria-expanded','false')}});
  fab.querySelector('[data-a=top]')?.addEventListener('click',()=>{scrollTo({top:0,behavior:reduce?'auto':'smooth'});fab.classList.remove('open')});
  fab.querySelector('[data-a=bot]')?.addEventListener('click',()=>{scrollTo({top:H.scrollHeight,behavior:reduce?'auto':'smooth'});fab.classList.remove('open')});
}

/* ===== 本页三级图标目录（与正文 一、 / 1.1 / 1.1.1 100% 同步） ===== */
const ol=d.getElementById('tocl');
function makeRow(href,num,ico,text,cls){
  const li=d.createElement('li');if(cls)li.className=cls;
  const r=d.createElement('div');r.className='row';
  const a=d.createElement('a');a.href=href;
  const tx=d.createElement('span');tx.className='tx';
  if(num){const nm=d.createElement('span');nm.className='nm';nm.textContent=num;tx.appendChild(nm)}
  if(ico){const ti=d.createElement('span');ti.className='ti';ti.textContent=ico;tx.appendChild(ti)}
  tx.append(text);
  a.appendChild(tx);
  a.title=(num?num+' ':'')+(ico?ico+' ':'')+text;
  r.appendChild(a);li.appendChild(r);
  return {li,a,r};
}
function kidsOf(li){
  let k=li.querySelector(':scope > .kids');
  if(!k){k=d.createElement('div');k.className='kids';const inn=d.createElement('ol');inn.className='in';k.appendChild(inn);li.appendChild(k)}
  return k.querySelector('.in');
}
function setOpen(li,open){
  if(!li)return;
  const t=li.querySelector(':scope > .row > .twisty');
  if(!t)return;
  li.classList.toggle('open',!!open);
  t.setAttribute('aria-expanded',open?'true':'false');
  t.setAttribute('aria-label',open?'折叠':'展开');
}
function addTwisty(li,open){
  if(li.querySelector(':scope > .row > .twisty'))return;
  const t=d.createElement('button');t.className='twisty';t.type='button';t.textContent='▾';
  t.setAttribute('aria-expanded',open?'true':'false');
  t.setAttribute('aria-label',open?'折叠':'展开');
  li.querySelector('.row').insertBefore(t,li.querySelector('a'));
  li.classList.toggle('open',!!open);
  t.addEventListener('click',e=>{e.preventDefault();e.stopPropagation();setOpen(li,!li.classList.contains('open'))});
}
const heads=[];
if(ol){
  const parts=[...d.querySelectorAll('main section.part')];
  parts.forEach((part,pi)=>{
    const h2=part.querySelector(':scope > h2');if(!h2)return;
    const pid=h2.id||part.id||('p'+(pi+1));
    if(!part.id&&!h2.id)part.id=pid;
    const pno=h2.dataset.no||((pi+1)+'、');
    const pic=h2.dataset.ic||'📌';
    const ptxt=h2.dataset.t||h2.textContent.trim();
    const {li:l1}=makeRow('#'+pid,pno,pic,ptxt,'l1');
    ol.appendChild(l1);
    heads.push({el:h2,id:pid});
    const secs=[...part.querySelectorAll(':scope > section.sec')];
    secs.forEach((sec,si)=>{
      const h3=sec.querySelector(':scope > h3');if(!h3)return;
      const sid=h3.id||sec.id||('s'+pi+'-'+si);
      if(!sec.id&&!h3.id)sec.id=sid;
      const sno=h3.dataset.no||((pi+1)+'.'+(si+1));
      const sic=h3.dataset.ic||'•';
      const stxt=h3.dataset.t||h3.textContent.trim();
      const {li:l2}=makeRow('#'+sid,sno,sic,stxt,'l2');
      kidsOf(l1).appendChild(l2);
      heads.push({el:h3,id:sid});
      const h4s=[...sec.querySelectorAll(':scope h4[id], :scope h4[data-t]')];
      h4s.forEach((h4,ki)=>{
        if(!h4.id)h4.id='h4-'+pi+'-'+si+'-'+ki;
        const n3=sno+'.'+(ki+1);
        const {li:l3}=makeRow('#'+h4.id,n3,'',h4.dataset.t||h4.textContent.trim(),'l3');
        kidsOf(l2).appendChild(l3);
        heads.push({el:h4,id:h4.id});
      });
      if(l2.querySelector('.kids'))addTwisty(l2,false);
    });
    if(l1.querySelector('.kids'))addTwisty(l1,pi===0||parts.length<=3);
  });
}

/* 展开到 1级 / 2级 / 3级 / 全部 */
const lvBtns=[...d.querySelectorAll('.toclv button[data-lv]')];
let tocManualLv=0;
function applyLevel(lv,manual){
  if(!ol)return;
  if(manual)tocManualLv=lv;
  ol.querySelectorAll('li.l1').forEach(li=>setOpen(li,lv>=2));
  ol.querySelectorAll('li.l2').forEach(li=>setOpen(li,lv>=3));
  lvBtns.forEach(btn=>btn.setAttribute('aria-pressed',String(+btn.dataset.lv===lv)));
}
lvBtns.forEach(btn=>btn.addEventListener('click',()=>applyLevel(+btn.dataset.lv,true)));
applyLevel(2,false);

/* 目录筛选 */
const links=ol?[...ol.querySelectorAll('a')]:[];
const q=d.getElementById('tocq');
q&&q.addEventListener('input',()=>{
  const v=q.value.trim().toLowerCase();
  if(!v){ol.querySelectorAll('li').forEach(li=>li.style.display='');applyLevel(2);return}
  ol.querySelectorAll('li').forEach(li=>{
    const hit=li.textContent.toLowerCase().includes(v);
    li.style.display=hit?'':'none';
    if(hit){let p=li.parentElement;while(p&&p!==ol){if(p.matches('li')){p.style.display='';setOpen(p,true)}p=p.parentElement}}
  });
});

/* 目录显示/隐藏 + 拖动调宽 */
const tg=()=>{
  if(wide()){b.classList.toggle('toc-off');try{LS.setItem('p5-toc',b.classList.contains('toc-off')?'off':'on')}catch(_){}}
  else b.classList.toggle('toc-open');
};
d.querySelectorAll('[data-a=toc]').forEach(btn=>btn.addEventListener('click',tg));
d.querySelector('.scrim')?.addEventListener('click',()=>b.classList.remove('toc-open'));
ol&&ol.addEventListener('click',e=>{
  const a=e.target.closest('a');if(!a)return;
  const l1=a.closest('li.l1');
  if(l1&&l1.querySelector('.kids'))setOpen(l1,true);
  if(!wide())b.classList.remove('toc-open');
});
const res=d.querySelector('.toc-resizer');
if(res){
  let drag=false;
  const setW=w=>{const n=Math.max(220,Math.min(640,Math.round(w)));H.style.setProperty('--toc',n+'px');try{LS.setItem('p5-tocw',String(n))}catch(_){}};
  res.addEventListener('pointerdown',e=>{if(!wide())return;drag=true;res.setPointerCapture(e.pointerId);b.classList.add('resizing')});
  res.addEventListener('pointermove',e=>{if(drag)setW(e.clientX)});
  const stop=()=>{drag=false;b.classList.remove('resizing')};
  res.addEventListener('pointerup',stop);res.addEventListener('pointercancel',stop);
  res.addEventListener('keydown',e=>{
    const cur=parseInt(getComputedStyle(H).getPropertyValue('--toc'))||300;
    if(e.key==='ArrowLeft'){e.preventDefault();setW(cur-20)}
    if(e.key==='ArrowRight'){e.preventDefault();setW(cur+20)}
  });
}

/* 滚动监听 + 进度条 + 自动展开当前章 */
const pr=d.querySelector('.prog');
let tick=0,lastL1=null;
const expandBranch=a=>{
  if(!a||!ol)return;
  const l1=a.closest('li.l1');
  const l2=a.closest('li.l2');
  if(l1&&l1!==lastL1&&tocManualLv<3){
    lastL1=l1;
    ol.querySelectorAll(':scope > li.l1').forEach(li=>setOpen(li,li===l1));
  }
  if(l1)setOpen(l1,true);
  if(l2&&l2.querySelector('.kids'))setOpen(l2,true);
};
const idMap=new WeakMap(heads.map(x=>[x.el,x.id]));
const io=new IntersectionObserver(es=>{es.forEach(e=>{if(e.isIntersecting){
  const id=idMap.get(e.target)||e.target.id;
  links.forEach(a=>a.classList.toggle('on',a.getAttribute('href')==='#'+id));
  const on=ol&&ol.querySelector('a.on');
  if(on){
    expandBranch(on);
    const nav=ol.closest('.tocnav')||ol;
    const r=on.getBoundingClientRect(),t=nav.getBoundingClientRect();
    if(r.top<t.top+8||r.bottom>t.bottom-8)on.scrollIntoView({block:'nearest'});
  }
}})},{rootMargin:'-14% 0px -74% 0px'});
heads.forEach(h=>io.observe(h.el));
addEventListener('scroll',()=>{if(tick)return;tick=requestAnimationFrame(()=>{tick=0;const m=H.scrollHeight-innerHeight;pr&&(pr.style.width=(m>0?scrollY/m*100:0)+'%')})},{passive:true});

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
  window.__openSearch = openSearch;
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

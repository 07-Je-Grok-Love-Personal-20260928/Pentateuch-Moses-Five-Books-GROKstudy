/* 摩西五经 GROKstudy v9.0.0 · 全站经文弹出（单节 / 多节 / 整章 / 多章标签页 + 4 圣经来源切换 + 本地离线零失败兜底） */
(function(){'use strict';
var BOOKS=[
  ['GEN','创','创世记',1],['EXO','出','出埃及记',2],['LEV','利','利未记',3],['NUM','民','民数记',4],['DEU','申','申命记',5],
  ['JOS','书','约书亚记',6],['JDG','士','士师记',7],['RUT','得','路得记',8],['1SA','撒上','撒母耳记上',9],['2SA','撒下','撒母耳记下',10],
  ['1KI','王上','列王纪上',11],['2KI','王下','列王纪下',12],['1CH','代上','历代志上',13],['2CH','代下','历代志下',14],
  ['EZR','拉','以斯拉记',15],['NEH','尼','尼希米记',16],['EST','斯','以斯帖记',17],['JOB','伯','约伯记',18],['PSA','诗','诗篇',19],
  ['PRO','箴','箴言',20],['ECC','传','传道书',21],['SNG','歌','雅歌',22],['ISA','赛','以赛亚书',23],['JER','耶','耶利米书',24],
  ['LAM','哀','耶利米哀歌',25],['EZK','结','以西结书',26],['DAN','但','但以理书',27],['HOS','何','何西阿书',28],['JOL','珥','约珥书',29],
  ['AMO','摩','阿摩司书',30],['OBA','俄','俄巴底亚书',31],['JON','拿','约拿书',32],['MIC','弥','弥迦书',33],['NAM','鸿','那鸿书',34],
  ['HAB','哈','哈巴谷书',35],['ZEP','番','西番雅书',36],['HAG','该','哈该书',37],['ZEC','亚','撒迦利亚书',38],['MAL','玛','玛拉基书',39],
  ['MAT','太','马太福音',40],['MRK','可','马可福音',41],['LUK','路','路加福音',42],['JHN','约','约翰福音',43],['ACT','徒','使徒行传',44],
  ['ROM','罗','罗马书',45],['1CO','林前','哥林多前书',46],['2CO','林后','哥林多后书',47],['GAL','加','加拉太书',48],['EPH','弗','以弗所书',49],
  ['PHP','腓','腓立比书',50],['COL','西','歌罗西书',51],['1TH','帖前','帖撒罗尼迦前书',52],['2TH','帖后','帖撒罗尼迦后书',53],
  ['1TI','提前','提摩太前书',54],['2TI','提后','提摩太后书',55],['TIT','多','提多书',56],['PHM','门','腓利门书',57],['HEB','来','希伯来书',58],
  ['JAS','雅','雅各书',59],['1PE','彼前','彼得前书',60],['2PE','彼后','彼得后书',61],['1JN','约壹','约翰一书',62],['2JN','约贰','约翰二书',63],
  ['3JN','约叁','约翰三书',64],['JUD','犹','犹大书',65],['REV','启','启示录',66]
];
var BN={},FHL={},BNUM={};
BOOKS.forEach(function(x){BN[x[0]]=x[2];FHL[x[0]]=x[1];BNUM[x[0]]=x[3]});

var SOURCES={
  'rcuv-local':{id:'rcuv-local',label:'和合本修订版 2010 · 本地',short:'RCUV 2010 · 本地'},
  'fhl-rcuv':{id:'fhl-rcuv',label:'和合本修订版 2010 · 信望爱',short:'RCUV 2010 · 信望爱'},
  'fhl-cuv':{id:'fhl-cuv',label:'和合本 CUV · 信望爱',short:'和合本 · 信望爱'},
  'bolls-cunps':{id:'bolls-cunps',label:'新标点和合本 CUNP · Bolls',short:'CUNP · Bolls'},
  'fhl-ncv':{id:'fhl-ncv',label:'圣经新译本 NCV · 信望爱',short:'新译本 · 信望爱'},
  'fhl-csb':{id:'fhl-csb',label:'中文标准译本 CSB · 信望爱',short:'标准译本 · 信望爱'}
};
function getSource(){
  try{
    var s=localStorage.getItem('pt_bible_src');
    if(s==='bolls-cuv')s='bolls-cunps';
    if(s&&SOURCES[s])return s;
  }catch(e){}
  return 'rcuv-local';
}
function setSource(id){
  if(!SOURCES[id])id='rcuv-local';
  try{localStorage.setItem('pt_bible_src',id)}catch(e){}
  if(cur&&pop&&!pop.hidden)open(cur,true);
  return id;
}

var me=document.querySelector('script[src*="verse.js"]'),ver=((me&&me.src||'').match(/[?&]v=([^&]+)/)||[])[1]||'';
var localCache={},remoteCache={},pop=null,cur=null,raf=0,lastY=0,activeChap=0,curRef=null;

function fetchTimeout(u,ms){
  var ctrl=typeof AbortController!=='undefined'?new AbortController():null;
  var t=ctrl?setTimeout(function(){try{ctrl.abort()}catch(e){}},ms||4500):0;
  return fetch(u,ctrl?{signal:ctrl.signal}:undefined).then(function(r){
    clearTimeout(t);if(!r.ok)throw new Error('HTTP '+r.status);return r.json();
  },function(err){clearTimeout(t);throw err});
}

function loadLocalBook(b){
  if(!localCache[b]){
    localCache[b]=fetch('assets/data/rcuv/'+b+'.json?v='+ver)
      .then(function(r){if(!r.ok)throw 0;return r.json()})
      .catch(function(){delete localCache[b];return null});
  }
  return localCache[b];
}

function cleanRemoteText(t){
  return String(t||'').replace(/<h2>.*?<\/h2>/gi,'').replace(/（#[^）]*）/g,'').replace(/<br\s*\/?>/gi,'\n').replace(/<[^>]+>/g,'').replace(/[ \t\u3000]+/g,'').trim();
}

function loadRemoteChap(src,b,c){
  var key=src+':'+b+'.'+c;
  if(remoteCache[key])return remoteCache[key];
  var p;
  if(src==='fhl-rcuv'||src==='fhl-cuv'||src==='fhl-ncv'||src==='fhl-csb'){
    var vmap={'fhl-rcuv':'rcuv','fhl-cuv':'unv','fhl-ncv':'ncv','fhl-csb':'csb'};
    var vcode=vmap[src];
    var u='https://bible.fhl.net/json/qb.php?chineses='+encodeURIComponent(FHL[b]||b)+'&chap='+c+'&version='+vcode+'&gb=1';
    p=fetchTimeout(u,4500).then(function(j){
      if(!j||!j.record||!j.record.length)throw new Error('empty');
      var v={};
      j.record.forEach(function(r){var s=String(r.sec);v[s]=cleanRemoteText(r.bible_text)});
      return{v:v,h:[],n:{},m:Object.keys(v).length,src:src};
    });
  }else if(src==='bolls-cunps'){
    var bid=BNUM[b];
    if(!bid)return Promise.reject(new Error('nobook'));
    var u2='https://bolls.life/get-chapter/CUNPS/'+bid+'/'+c+'/';
    p=fetchTimeout(u2,4500).then(function(arr){
      if(!Array.isArray(arr)||!arr.length)throw new Error('empty');
      var v={};
      arr.forEach(function(r){v[String(r.verse)]=cleanRemoteText(r.text)});
      return{v:v,h:[],n:{},m:arr.length,src:src};
    });
  }else{
    return Promise.reject(new Error('unknown'));
  }
  remoteCache[key]=p.catch(function(e){delete remoteCache[key];throw e});
  return remoteCache[key];
}

function getLocalChapData(d,c){
  if(!d||!d.v||!d.v[c])return null;
  return{v:d.v[c],h:(d.h&&d.h[c])||[],n:(d.n&&d.n[c])||{},m:(d.m&&d.m[c])||Object.keys(d.v[c]).length,src:'rcuv-local'};
}

/* Load a single chapter with automatic zero-failure fallback chain */
function loadChap(b,c){
  var want=getSource();
  if(want==='rcuv-local'){
    return loadLocalBook(b).then(function(d){
      var ch=getLocalChapData(d,c);
      return{ch:ch,used:'rcuv-local',fallback:false};
    });
  }
  var chain=want==='fhl-cuv'?['fhl-cuv','bolls-cunps']:[want];
  function tryAt(i){
    if(i>=chain.length){
      return loadLocalBook(b).then(function(d){
        return{ch:getLocalChapData(d,c),used:'rcuv-local',fallback:true};
      });
    }
    return loadRemoteChap(chain[i],b,c).then(function(ch){
      return{ch:ch,used:chain[i],fallback:chain[i]!==want};
    }).catch(function(){return tryAt(i+1)});
  }
  return tryAt(0);
}

function parse(s){
  if(!s)return null;
  // Multi-chapter list: e.g. GEN.5,10,11,36
  var ml=s.match(/^(\w+)\.(\d+(?:,\d+)+)$/);
  if(ml){
    var chs=ml[2].split(',').map(Number);
    return{b:ml[1],kind:'chlist',chs:chs,c1:chs[0],c2:chs[chs.length-1],v1:0,v2:0};
  }
  var m=s.match(/^(\w+)\.(\d+)\.(\d+)(?:-(\d+)\.(\d+))?$/);
  if(!m)return null;
  var c1=+m[2],v1=+m[3],c2=m[4]?+m[4]:c1,v2=m[5]?+m[5]:v1;
  if(v1===0){
    var list=[];for(var c=c1;c<=c2;c++)list.push(c);
    return{b:m[1],kind:list.length>1?'chrange':'chap',chs:list,c1:c1,c2:c2,v1:0,v2:0};
  }
  var vchs=[];for(var k=c1;k<=c2;k++)vchs.push(k);
  return{b:m[1],kind:'verse',chs:vchs,c1:c1,c2:c2,v1:v1,v2:v2};
}

function unit(r){return r.b==='PSA'?' 篇':' 章'}
function title(r){
  var n=BN[r.b]||r.b;
  if(r.kind==='chlist')return n+' 第 '+r.chs.join('、')+unit(r);
  if(r.kind==='chap')return n+' 第 '+r.c1+unit(r);
  if(r.kind==='chrange')return n+' 第 '+r.c1+'–'+r.c2+unit(r);
  return n+' '+r.c1+':'+r.v1+(r.c2!==r.c1?'–'+r.c2+':'+r.v2:(r.v2!==r.v1?'–'+r.v2:''));
}
function url(r,c){return'https://www.bible.com/bible/140/'+r.b+'.'+(c||r.c1)+'.RCUVSS'}
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function fmt(t){return esc(t).replace(/\{([^{}]*)\}/g,'<u>$1</u>').replace(/\n/g,'<br>')}
function plain(t){return String(t||'').replace(/[{}]/g,'').replace(/\n/g,'')}

function renderChapterHtml(r,c,ch){
  if(!ch||!ch.v)return{h:'<p class="vpx">⚠️ 经文数据暂时无法载入，请稍后重试或切换圣经来源。</p>',t:''};
  var headMap={};
  (ch.h||[]).forEach(function(x){
    if(!headMap[x[0]])headMap[x[0]]=[];
    headMap[x[0]].push(x);
  });
  var o='',tx='',notes=[];
  var keys=Object.keys(ch.v).map(Number).filter(function(n){return n>0}).sort(function(a,b){return a-b});
  keys.forEach(function(v){
    var t=ch.v[v];
    if(headMap[v]){
      headMap[v].forEach(function(hx){
        o+='<div class="vpsec">'+esc(hx[1])+(hx[2]?'<em>（平行：'+esc(hx[2])+'）</em>':'')+'</div>';
      });
    }
    if(t==='')return;
    o+='<p class="vpv"><sup>'+v+'</sup>'+fmt(t)+'</p>';
    tx+=c+':'+v+' '+plain(t)+'\n';
    if(ch.n&&ch.n[v])ch.n[v].forEach(function(x){notes.push(c+':'+v+' '+x)});
  });
  if(notes.length)o+='<div class="vpn">'+notes.map(function(x){return'<p>注 '+fmt(x)+'</p>'}).join('')+'</div>';
  return{h:o||'<p class="vpx">⚠️ 本章暂无经文内容。</p>',t:tx.trim()};
}

function renderVersesHtml(r,chapResults){
  var o='',tx='',notes=[];
  for(var i=0;i<r.chs.length;i++){
    var c=r.chs[i],res=chapResults[i],ch=res&&res.ch;
    if(!ch||!ch.v)continue;
    var a=c===r.c1?r.v1:1,b=c===r.c2?r.v2:(ch.m||176);
    // Graceful handling for 2CO.13.14 (merged into 13:13 in RCUV 2010)
    if(r.b==='2CO'&&c===13&&a===14&&b===14&&!ch.v[14]&&ch.v[13]){
      o+='<p class="vpv"><sup>13</sup>'+fmt(ch.v[13])+'</p>';
      o+='<div class="vpn"><p>注：和合本修订版 2010 将哥林多后书 13:13–14 合并为第 13 节（部分译本分作 13–14 节）。</p></div>';
      tx+='13:13 '+plain(ch.v[13]);
      continue;
    }
    for(var v=a;v<=b;v++){
      var t=ch.v[v];
      if(t===undefined){
        if(r.b==='2CO'&&c===13&&v===14&&ch.v[13]){
          notes.push('和合本修订版 2010 将哥林多后书 13:13–14 合并为第 13 节');
        }
        continue;
      }
      if(t===''){
        o+='<p class="vpv vpom"><sup>'+(r.c2!==r.c1?c+':':'')+v+'</sup>（和合本修订版并入上一节或古卷无此节）</p>';
        continue;
      }
      var lab=(r.c2!==r.c1?c+':':'')+v;
      o+='<p class="vpv"><sup>'+lab+'</sup>'+fmt(t)+'</p>';
      tx+=lab+' '+plain(t)+'\n';
      if(ch.n&&ch.n[v])ch.n[v].forEach(function(x){notes.push(lab+' '+x)});
    }
  }
  if(notes.length)o+='<div class="vpn">'+notes.map(function(x){return'<p>注 '+fmt(x)+'</p>'}).join('')+'</div>';
  if(!o)o='<p class="vpx">⚠️ 暂未查到该节经文，请点下方链接在线阅读或切换圣经来源。</p>';
  return{h:o,t:tx.trim()};
}

function ensure(){
  if(pop)return pop;
  pop=document.createElement('div');pop.className='vpop';pop.setAttribute('role','dialog');pop.setAttribute('aria-modal','false');pop.hidden=true;
  pop.innerHTML=
    '<div class="vphd"><div class="vptw"><b class="vpt"></b><span class="vpsrc"></span></div>'
    +'<div class="vpa"><button type="button" class="vpk" title="复制经文">复制</button><button type="button" class="vpxb" aria-label="关闭">✕</button></div></div>'
    +'<div class="vptabs" hidden role="tablist" aria-label="切换章节"></div>'
    +'<div class="vpbd"></div>'
    +'<div class="vpft"><span class="vpft-s"></span><a class="vpl" target="_blank" rel="noopener">在线全章 ↗</a></div>';
  document.body.appendChild(pop);
  pop.querySelector('.vpxb').addEventListener('click',function(){close(true)});
  pop.querySelector('.vpk').addEventListener('click',function(){
    var b=this,t=pop._txt;if(!t)return;
    (navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).catch(function(){
      var ta=document.createElement('textarea');ta.value=t;ta.style.cssText='position:fixed;opacity:0';document.body.appendChild(ta);ta.select();try{document.execCommand('copy')}catch(e){}ta.remove();
    }).finally(function(){b.textContent='已复制';setTimeout(function(){b.textContent='复制'},1200)});
  });
  pop.querySelector('.vptabs').addEventListener('click',function(e){
    var btn=e.target.closest('button[data-ch]');
    if(!btn||!curRef)return;
    var chNum=+btn.dataset.ch;
    if(chNum===activeChap)return;
    renderSelectedChapter(curRef,chNum);
  });
  // Mobile bottom sheet drag-down to dismiss
  var hd=pop.querySelector('.vphd'),sy=0,dy=0;
  hd.addEventListener('touchstart',function(e){if(!pop.classList.contains('sheet'))return;sy=e.touches[0].clientY;dy=0},{passive:true});
  hd.addEventListener('touchmove',function(e){if(!sy)return;dy=Math.max(0,e.touches[0].clientY-sy);pop.style.transform='translateY('+dy+'px)'},{passive:true});
  hd.addEventListener('touchend',function(){if(!sy)return;sy=0;if(dy>60)close();else pop.style.transform=''});
  return pop;
}

function updateSourceBadge(used,fallback){
  var bdg=pop.querySelector('.vpsrc');
  var fts=pop.querySelector('.vpft-s');
  var info=SOURCES[used]||SOURCES['rcuv-local'];
  if(fallback){
    bdg.textContent='已自动回退 · 本地和合本修订版 2010';
    bdg.classList.add('fb');
    fts.textContent='在线源不可达，已自动回退至本地离线 RCUV 2010';
  }else{
    bdg.textContent=info.short;
    bdg.classList.remove('fb');
    fts.textContent=info.label;
  }
}

function place(keep){
  if(!pop||!cur)return;
  var mob=innerWidth<=700;
  pop.classList.toggle('sheet',mob);
  if(mob){pop.style.left=pop.style.top=pop.style.width='';return}
  var r=cur.getBoundingClientRect();
  if(keep==='scroll'&&(r.bottom<0||r.top>innerHeight)){close();return}
  var tocEl=document.getElementById('toc');
  var leftMin=12;
  if(tocEl&&innerWidth>1024&&!document.body.classList.contains('toc-off')){
    var tr=tocEl.getBoundingClientRect();
    if(tr.width>0&&tr.right>0)leftMin=Math.max(12,Math.round(tr.right)+12);
  }
  var w=Math.min(curRef&&curRef.kind!=='verse'?520:460,innerWidth-leftMin-12);
  pop.style.width=w+'px';
  var ph=pop.offsetHeight||280,gap=8;
  var y=r.bottom+gap;if(y+ph>innerHeight-12&&r.top-gap-ph>12)y=r.top-gap-ph;
  y=Math.max(12,Math.min(y,innerHeight-ph-12));
  var px=cur._px!=null?cur._px:(r.left+r.right)/2;
  var x=Math.max(leftMin,Math.min(px-w/2,innerWidth-w-12));
  pop.style.left=Math.round(x)+'px';pop.style.top=Math.round(y)+'px';
}

function renderSelectedChapter(r,chNum){
  activeChap=chNum;
  var tabs=pop.querySelector('.vptabs');
  tabs.querySelectorAll('button[data-ch]').forEach(function(b){
    var on=+b.dataset.ch===chNum;
    b.classList.toggle('on',on);
    b.setAttribute('aria-selected',on?'true':'false');
  });
  var bd=pop.querySelector('.vpbd');
  bd.innerHTML='<p class="vpx vpld">载入第 '+chNum+unit(r)+'…</p>';
  pop.querySelector('.vpl').href=url(r,chNum);
  loadChap(r.b,chNum).then(function(res){
    if(curRef!==r||activeChap!==chNum)return;
    updateSourceBadge(res.used,res.fallback);
    var o=renderChapterHtml(r,chNum,res.ch);
    bd.innerHTML=o.h;
    pop._txt=(BN[r.b]||r.b)+' 第 '+chNum+unit(r)+'\n'+o.t;
    pop.querySelector('.vpk').hidden=!o.t;
    bd.scrollTop=0;
    place(true);
  });
}

function open(el,forceReload){
  var r=parse(el.dataset.r||'');if(!r)return;
  if(cur&&cur!==el){cur.classList.remove('on');cur.setAttribute('aria-expanded','false')}
  cur=el;curRef=r;el.classList.add('on');el.setAttribute('aria-expanded','true');
  var p=ensure();
  p.querySelector('.vpt').textContent=title(r);
  p.querySelector('.vpl').href=url(r,r.c1);
  var tabs=p.querySelector('.vptabs');
  var bd=p.querySelector('.vpbd');
  bd.innerHTML='<p class="vpx vpld">载入经文…</p>';
  if(!forceReload){p.classList.remove('in');p.hidden=false;lastY=scrollY;place();requestAnimationFrame(function(){p.classList.add('in')})}

  if(r.kind==='chap'||r.kind==='chrange'||r.kind==='chlist'){
    if(r.chs.length>1){
      tabs.hidden=false;
      tabs.innerHTML=r.chs.map(function(c){
        return '<button type="button" role="tab" data-ch="'+c+'" aria-selected="false">第 '+c+unit(r)+'</button>';
      }).join('');
    }else{
      tabs.hidden=true;tabs.innerHTML='';
    }
    renderSelectedChapter(r,r.chs[0]);
    return;
  }

  // Verse or verse-range
  tabs.hidden=true;tabs.innerHTML='';activeChap=0;
  Promise.all(r.chs.map(function(c){return loadChap(r.b,c)})).then(function(results){
    if(cur!==el)return;
    var first=results[0]||{used:'rcuv-local',fallback:false};
    var anyFb=results.some(function(x){return x&&x.fallback});
    updateSourceBadge(first.used,anyFb);
    var o=renderVersesHtml(r,results);
    bd.innerHTML=o.h;
    p._txt=title(r)+'\n'+o.t;
    p.querySelector('.vpk').hidden=!o.t;
    bd.scrollTop=0;
    place(true);
  });
}

function close(focus){
  if(!pop||pop.hidden)return;
  pop.classList.remove('in');pop.hidden=true;pop.style.transform='';
  if(cur){cur.classList.remove('on');cur.setAttribute('aria-expanded','false');if(focus)try{cur.focus({preventScroll:true})}catch(e){}}
  cur=null;curRef=null;activeChap=0;
}

function act(el,e){
  e.preventDefault();e.stopPropagation();
  if(el===cur){close();return}
  el._px=e.clientX!=null&&e.detail?e.clientX:null;el._py=e.clientY;
  open(el);
}

document.addEventListener('click',function(e){
  var el=e.target.closest&&e.target.closest('.vr[data-r]');
  if(el){act(el,e);return}
  if(pop&&!pop.hidden&&!pop.contains(e.target))close();
},true);
document.addEventListener('keydown',function(e){
  if(e.key==='Escape'&&cur){close(true);return}
  var el=e.target.closest&&e.target.closest('.vr[data-r]');
  if(el&&(e.key==='Enter'||e.key===' '))act(el,e);
});

/* Prefetch local book JSON on hover/press/focus */
function pre(e){
  var el=e.target.closest&&e.target.closest('.vr[data-r]');
  if(el){var b=(el.dataset.r||'').split('.')[0];if(b)loadLocalBook(b)}
}
document.addEventListener('pointerover',pre,{passive:true});
document.addEventListener('pointerdown',pre,{passive:true});
document.addEventListener('focusin',pre);

addEventListener('scroll',function(){
  if(!cur||raf)return;
  raf=requestAnimationFrame(function(){
    raf=0;
    if(pop.classList.contains('sheet')){if(Math.abs(scrollY-lastY)>innerHeight*0.9)close();return}
    place('scroll');
  });
},{passive:true});
addEventListener('resize',function(){if(cur)place()},{passive:true});

window.__verse={open:open,close:function(){close()},getSource:getSource,setSource:setSource,get cur(){return cur}};
})();

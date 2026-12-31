
/* ---------- اللعب ---------- */
function send(a){hide();fold='';aim=null;aimG=null;if(G.mode==='spec')return;if(G.mode==='guest'){if(G.q)return toast(t('لحظة…'));G.q={a:rid(),d:a};G.room.send('h',{k:'act',c:G.cid,...G.q});return}
 const e=E.act(G.s,0,a);if(e)toast(t(e));play()}
const sigOf=s=>s.pend?s.pend.id+':'+s.pend.T.map(x=>x.st+x.chain.length+x.pid+(x.done?1:0)).join():'';
function play(){const g=G;if(!g)return;C?.watch(false);if(g.mode==='solo')C?.where(1);$('#home').hidden=true;$('#game').hidden=false;look();
 if(g.s){const s=g.s;g.v=E.view(s,0);if(g.mode==='solo')ls.set('qd5-save',s.win==null?s:null);else{ls.set('qd5-host',s.win==null?{code:g.code,s,seats:g.seats,ch:g.ch}:null);g.push();g.pub()}
  /* المهلة: اللي بيتدخل عنده الوقت المختار، والمقصود بالحركة عنده الضعف */
  const sg=sigOf(s),win=s.pend?.T.some(x=>!x.done&&x.st==='win'&&E.open(s,x).length);
  if(sg!==winSig||!win){winSig=sg;clearTimeout(winT);if(win&&s.opt.time){const T=s.opt.time*(window.QD_FAST?60:1000);winT=setTimeout(()=>{if(G!==g||sigOf(s)!==sg)return;E.expire(s,0);if(sigOf(s)===sg)winT=setTimeout(()=>{if(G===g&&sigOf(s)===sg){E.expire(s,1);play()}},T);play()},T)}}
  clearTimeout(botT);const w=E.waiting(s).find(i=>s.P[i].bot||s.P[i].off);
  if(w!=null)botT=setTimeout(()=>{if(G!==g)return;const a=AI.move(s,w,s.P[w].bot||3);if(E.act(s,w,a)&&!s.pend&&s.cur===w)E.act(s,w,{t:'end'});play()},window.QD_FAST||(s.pend?1400:s.plays===3?2100:1900))}
 draw()}
const lots=p=>GK.filter(g=>p.L[g]).sort((a,b)=>E.full(p,b)-E.full(p,a)||E.cnt(p,b)-E.cnt(p,a)).map(g=>{const b=(p.B[g]||[]).reduce((q,b)=>q+b.v,0),n=E.cnt(p,g),z=E.size(g);return`<span class="lot ${E.full(p,g)?'f':''}" style="--c:${GROUPS[g].c};--i:${ink(g)}"><b>${GROUPS[g].n}<s> ${n}/${z}</s></b><i>${Array.from({length:Math.max(z,n)},(_,i)=>`<u class="${i<n?'a':''}"></u>`).join('')}</i>${b?`<em>+${b}</em>`:''}${p.K[g]!=null?`<em>${t('مقفلة')}</em>`:''}</span>`}).join('');
const flags=p=>(p.shield?`<span class="tag">${t('محمي، الدورة {0}',3-p.shield)}</span>`:'')+(p.sleep?`<span class="tag">${NAMES.sleep.n}</span>`:'')+(p.one?`<span class="tag">${t('حركة وحدة')}</span>`:'')+(p.nodraw?`<span class="tag">${t('بدون سحب')}</span>`:'');
function keep(el,html){const x=el.scrollLeft,y=el.scrollTop;el.innerHTML=html;el.scrollLeft=x;el.scrollTop=y}
const RX=(R,c)=>{if(!R)return null;if(R.x.st==='win'||R.x.st==='wake')return R.o.find(o=>o.c===c)||(R.x.st==='wake'&&CARDS[c].a==='awake'?{r:'awake',c}:null);return null};
/* الرد المطلوب مني: الطلب اللي عليّ أنا قبل طلبات غيري، عشان بطاقة الرفض ما تروح للاعب ثاني */
function mineX(v){const q=v.pend;if(!q||v.spec||v.win!=null)return null;const T=q.T.map((x,i)=>({x,i})).filter(o=>!o.x.done).sort((a,b)=>(b.x.pid===v.me)-(a.x.pid===v.me));
 for(const{x,i}of T){if(x.st!=='win'){if(x.pid===v.me)return{x,i,o:[]};continue}if(x.pass.includes(v.me))continue;const o=E.react(v,v.me,x);if(o.length)return{x,i,o,by:x.pid!==v.me&&q.from!==v.me}}return null}
/* تعابير اللاعبين */
const SADB=b=>/^-/.test(b)||b==='broke';function mood(v,i){const p=v.P[i];if(v.win!=null)return v.win===i?'laugh':'sad';const T=v.pend?.T.find(x=>x.pid===i&&!x.done);if(T)return v.pend.from===i?'smug':'shock';if(v.pend?.from===i)return'smug';if(p.sleep)return'sleep';
 const l=v.log.slice(-2).reverse().find(l=>l.w===i&&l.b);if(l)return SADB(l.b)?'sad':['no','iron','stop','rev','debt','norent'].includes(l.b)?'angry':'laugh';if(v.cur===i)return'think';if(E.sets(p)>=v.opt.need-1)return'cool';return IDLE[p.av]==='sleep'?'calm':IDLE[p.av]||'calm'}
const say=(v,i)=>{const c=bubs[i];if(c&&Date.now()-c.t<4600)return`<span class="say talk">${esc(c.x)}</span>`;const l=v.log.slice(-2).reverse().find(l=>l.w===i&&l.b);return l?`<span class="say ${SADB(l.b)?'neg':''} ${l.i>lastSay?'new':''}">${esc(bub(l.b))}</span>`:''};let lastSay=0,lastTop=null;
/* أماكن اللاعبين حول الطاولة حسب حجم الشاشة */
function geo(n){const e=$('#game'),W=e.clientWidth,H=e.clientHeight,wide=W>=760,bu=wide?Math.max(92,Math.min(H*.2,250,W/n*.85)):Math.min(W/n*1.16,H*.145,132),top=wide?26:40,TW=W*(wide?1.1:1.6),TY=top+bu*.80,TH=H*(wide?1.10:1.02)-TY,cy=TY+TH/2,sp=[0,0,.2,.31,.355,.385][n];
 const at=k=>{const x=wide?W*(.5+(n>1?sp*(1-2*k/(n-1)):0)):W*(1-(k+.5)/n),y=cy-TH/2*Math.sqrt(1-((x-W/2)/(TW/2))**2);return{x,y}};return{W,H,wide,bu,TW,TY,TH,rim:TH*.085,at,cw:wide?W/n*.94:W/n-3}}
const bust=(v,i,k,g)=>{const q=v.P[i],n=hn(q),{x,y}=g.at(k),m=Math.min(n,7),T=v.pend?.T.some(x=>x.pid===i&&!x.done)&&v.pend.from!==i;return`<button class="bust ${v.cur===i?'on':''} ${T?'hit':''}" data-i="${i}" tabindex="-1" style="left:${x}px;top:${y+g.rim*.5}px;width:${g.bu}px">${faceP(q,mood(v,i))}<span class="fan">${Array.from({length:m},(_,j)=>`<i style="--r:${(j-(m-1)/2)*9}deg"></i>`).join('')}<b>${n}</b></span></button>`};
const seat=(v,i,k,g)=>{const q=v.P[i],{x,y}=g.at(k),T=v.pend?.T.some(x=>x.pid===i&&!x.done)&&v.pend.from!==i,s=E.sets(q),b=say(v,i);return`<button class="seat ${v.cur===i?'on':''} ${T?'hit':''}" data-i="${i}" style="left:${x}px;top:${y+g.rim*.22}px;width:${g.cw}px"><span class="nm">${bdP(q)}${esc(q.name)}${q.off?` (${t('منقطع')})`:''}</span><span class="st" aria-label="${t('البنك {0}، {1} من {2} مجموعات، يده {3}',E.sum(q.bank),s,v.opt.need,hn(q))}"><span class="bk"><i></i>${E.sum(q.bank)}</span><span class="ss">${Array.from({length:v.opt.need},(_,j)=>`<i class="${j<s?'a':''}"></i>`).join('')}</span></span><span class="lots">${flags(q)}${lots(q)}</span></button>${b?`<span class="sayw ${x<g.bu*.7?'l':x>(g.wide?g.W*.7:g.W-g.bu*.7)?'r':''}" style="left:${g.wide?(x>g.W*.7?x-g.bu*.36:x+g.bu*.36):x}px;top:${y+g.rim*.5-g.bu*(g.wide?.86:1.02)}px">${b}</span>`:''}`};
const hits=(a,b)=>a.left<b.right-2&&b.left<a.right-2&&a.top<b.bottom-2&&b.top<a.bottom-2;
let lastCur=null,rz;addEventListener('resize',()=>{clearTimeout(rz);rz=setTimeout(()=>{if(G?.v&&!$('#game').hidden)draw()},120)});
function draw(){const v=G.v,me=v.me,p=v.P[me],my=!v.spec&&v.cur===me&&!v.pend&&v.win==null,R=mineX(v),need=v.opt.need;if(drag&&!drag.live)dragEnd();
 const ord=v.P.map((_,i)=>(me+i)%v.P.length).slice(1);
 const L=v.log.slice(-2).reverse(),top=v.disc.at(-1),g=geo(ord.length),lw=L[0]?.w,k0=ord.indexOf(lw),fr=k0>=0?g.at(k0):{x:g.W/2,y:g.H*.95};
 $('#scene').innerHTML=`${ord.map((i,k)=>bust(v,i,k,g)).join('')}<div class="felt ${g.wide?'':'p'}" style="left:${(g.W-g.TW)/2}px;top:${g.TY}px;width:${g.TW}px;height:${g.TH}px"></div>${ord.map((i,k)=>seat(v,i,k,g)).join('')}`;
 $('#game').classList.toggle('my',!v.spec&&v.cur===me&&v.win==null);eye();chatIcon();
 $('#table').innerHTML=`<div class="mid"><div class="piles"><div class="pile deck" aria-label="${t('باقي {0} بطاقة',v.deck)}">${backHTML()}<small>${v.deck}</small></div><div class="pile ${top!==lastTop?'pop':''}">${top!=null?`<button id="topc" aria-label="${t('آخر بطاقة')}">${cardHTML(top,'hc')}</button>`:'<span class="hole"></span>'}</div></div><div id="msg" aria-live="polite">${L.map(l=>`<p>${esc(logText(v,l))}</p>`).join('')}</div></div>`;
 if(top!==lastTop){const r=$('.mid').getBoundingClientRect(),o=$('#game').getBoundingClientRect();$('.mid').style.cssText=`--dx:${fr.x-(r.left+r.width/2-o.left)}px;--dy:${fr.y-(r.top+r.height/2-o.top)}px`}
 {const s=v.log.filter(l=>l.i>lastSay&&l.b&&l.c!=null&&l.w!=null&&'play re cheque chg0 chg'.includes(l.k)).at(-1);if(s&&lastSay)spot(v,s,fr)}
 lastTop=top;lastSay=v.log.at(-1)?.i||0;
 document.querySelectorAll('.seat,.bust').forEach(b=>b.onclick=()=>table(+b.dataset.i));if($('#topc'))$('#topc').onclick=()=>sheet(`<div class="big1">${cardHTML(top)}</div>`);
 if(!v.spec&&v.cur===me&&lastCur!==me&&v.win==null){const f=$('#flash');f.hidden=true;void f.offsetWidth;f.hidden=false;clearTimeout(f.t);f.t=setTimeout(()=>f.hidden=true,1300)}lastCur=v.cur;
 $('#auc').hidden=!v.auc.length;$('#auc').innerHTML=v.auc.map(u=>{const b=u.bids.slice().sort((a,b)=>b.amt-a.amt)[0];return`<button data-u="${u.id}">${NAMES.auction.n}: ${esc(CARDS[u.c].n)}${SEP()}${b?t('{0} من {1}',M(b.amt),esc(v.P[b.pid].name)):t('بدون سعر')}${SEP()}${u.left===2?t('باقي دورتين'):t('باقي دورة')}</button>`}).join('');
 document.querySelectorAll('#auc button').forEach(b=>b.onclick=()=>bid(+b.dataset.u));
 const gs=GK.filter(g=>p.L[g]).sort((a,b)=>E.full(p,b)-E.full(p,a)||E.cnt(p,b)-E.cnt(p,a)),you=v.spec?esc(p.name):'';
 const bk=p.bank.slice().sort((a,b)=>CARDS[b].v-CARDS[a].v);$('#bank').innerHTML=`<button data-bank aria-label="${t('افتح بنكك')}"><h3>${v.spec?t('البنك'):t('بنكك')}</h3><b class="tot">${E.sum(p.bank)}<small>${LANG==='en'?'M':t('مليون')}</small></b><span class="notes">${bk.slice(0,5).map(c=>cardHTML(c,'mini')).join('')||`<em>${t('فاضي')}</em>`}</span></button>`;
 keep($('#mine'),`<h3>${v.spec?t('أراضي {0}',you):t('أراضيك')} <b>${t('{0} من {1}',E.sets(p),need)}</b>${flags(p)}</h3><div class="rowl">`+(gs.map(g=>`<div class="stk ${E.full(p,g)?'f':''}" data-g="${g}"><small>${E.full(p,g)?t('كاملة'):t('{0} من {1}',E.cnt(p,g),E.size(g))}${SEP()}${t('إيجار')} ${E.rent(p,g)}</small><div class="pile2">${p.L[g].map(c=>`<button data-c="${c}" aria-label="${esc(CARDS[c].n)}">${cardHTML(c,'mini',g)}</button>`).join('')}</div>${(p.B[g]||[]).map(b=>`<span class="tag">${CARDS[b.c].a==='magic'||CARDS[b.c].a==='copy'?t('مبنى'):CARDS[b.c].n} +${b.v}</span>`).join('')}${p.K[g]!=null?`<span class="tag">${NAMES.lock.n}</span>`:''}</div>`).join('')||`<p class="empty">${v.spec?'':t('أراضيك بتطلع هنا.')+'<br>'+t('كمّل {0} مجموعات وتفوز.',need)}</p>`)+'</div>');
 document.querySelectorAll('#mine [data-c]').forEach(b=>b.onclick=()=>mineCard(+b.dataset.c));document.querySelectorAll('#bank [data-bank]').forEach(b=>b.onclick=()=>table(me));
 const pk=v.peek&&v.peek.by===me&&!v.spec;
 const av=`<span class="mya">${say(v,me)}${faceP(p,mood(v,me))}</span>`;$('#bar').className=!v.spec&&v.cur===me&&v.win==null?'on':'';$('#bar').innerHTML=av+(v.spec?`<b>${you}</b><span class="lv">${t('مشاهدة مباشرة')}</span><button class="btn y" id="sx">${t('اطلع')}</button>`:R&&R.x.st!=='win'?`<b>${t('لازم ترد')}</b><button class="btn y" id="rsp">${t('رد الحين')}</button>`:my?`<b>${t('دورك')}</b><span class="dots" aria-label="${t('باقي {0} حركات',v.plays)}">${Array.from({length:Math.max(3,v.plays)},(_,i)=>`<i class="${i<v.plays?'a':''}"></i>`).join('')}</span>${pk?`<button class="btn o" id="pk" style="margin:0">${t('الأوراق اللي شفتها')}</button>`:''}<button class="btn y" id="end">${t('خلصت دوري')}</button>`:`<b>${v.win!=null?t('انتهت اللعبة'):v.pend?t('ننتظر الرد…'):t('دور {0}',esc(v.P[v.cur].name))}</b>`);
 if($('#end'))$('#end').onclick=()=>send({t:'end'});if($('#rsp'))$('#rsp').onclick=()=>{fold='';respond(R)};if($('#pk'))$('#pk').onclick=showPeek;if($('#sx'))$('#sx').onclick=()=>{leave();home()};
 const ko={land:0,joker:1,rent:2,rentany:3,act:4,money:5},tyo={due:0,est:1,bld:2,mov:3,jok:4,ref:5};
 if(v.spec&&!Array.isArray(p.hand))keep($('#hand'),Array.from({length:p.hand},()=>`<span class="bkc">${backHTML('hc')}</span>`).join(''));
 else keep($('#hand'),p.hand.slice().sort((a,b)=>{const A=CARDS[a],B=CARDS[b];return !!RX(R,b)-!!RX(R,a)||ko[A.k]-ko[B.k]||(tyo[A.ty]||0)-(tyo[B.ty]||0)||a-b}).map(c=>`<button data-v="${c}" class="${RX(R,c)?'can':''}" aria-label="${esc(CARDS[c].n)}">${cardHTML(c,'hc')}</button>`).join(''));
 {const h=$('#hand'),B=[...h.children],w=B[0]?.offsetWidth||0,n=B.length,room=h.clientWidth-24,min=g.wide?-w*.8:5,m=n>1?Math.max(min,Math.min(9,(room-n*w)/(n-1))):0;h.classList.toggle('sc',n*w+(n-1)*m>room+2);B.forEach((b,i)=>{if(i)b.style.marginInlineStart=m+'px';b.style.zIndex=i;if(b.tagName==='BUTTON')grab(b,+b.dataset.v)});
  if(R&&R.x.st==='win'&&h.dataset.r!==rk(R)){h.dataset.r=rk(R);h.scrollLeft=0}}
 netbar();strip(R);{const e=$('#rb');e.style.bottom=e.hidden?'':($('#game').getBoundingClientRect().bottom-$(g.wide?'#hand':'#bar').getBoundingClientRect().top+(g.wide?-4:2))+'px'}fit();
 if(v.win!=null)return over();
 if(R&&R.x.st!=='win'){if(fold!==rk(R)&&shKey!==rk(R))respond(R)}else if(shKey[0]==='~'||['wait','host','over'].includes(shKey))hide();
 if((!my&&shKey==='turn')||(shKey==='rx'&&!R))hide();
 if(pk&&peekSeen!==v.peek.id){peekSeen=v.peek.id;showPeek()}}
/* إذا زحمت الأراضي نصغّرها بدل ما تتراكب */
function fit(){const s=$('#scene'),n='n'+(G.v.P.length-1)+' ';const O=()=>[$('.mid'),$('#mine'),$('#bank button')].filter(Boolean).map(e=>e.getBoundingClientRect());
 for(const c of['','t1','t1 t2']){s.className=n+c;const o=O(),S=[...s.querySelectorAll('.seat')].map(e=>{const r=e.getBoundingClientRect(),l=e.querySelector('.lots').lastElementChild?.getBoundingClientRect();return{left:r.left,right:r.right,top:r.top,bottom:l?l.bottom:r.bottom}});if(!S.some(a=>o.some(b=>hits(a,b))))break}}
/* البطاقة اللي انلعبت تطلع كبيرة بوصفها */
let spT;function spot(v,l,fr){const e=$('#spot'),o=$('#game').getBoundingClientRect(),m=$('#table').getBoundingClientRect(),me=!v.spec&&l.w===v.me;clearTimeout(spT);e.className='';e.innerHTML=`<div>${cardHTML(l.c)}<p>${esc(logText(v,l))}</p></div>`;
 const h=e.firstChild.offsetHeight,top=Math.max(o.top+46,Math.min(m.bottom-o.top-h+6,innerHeight*.5-h/2))-o.top;e.style.cssText=`top:${top}px;--dx:${fr.x-o.width/2}px;--dy:${fr.y-top-h/2}px`;void e.offsetWidth;e.className='go';spT=setTimeout(()=>{e.className='bye';spT=setTimeout(()=>{e.innerHTML=''},300)},window.QD_FAST?200:me?1500:2300)}
const rk=R=>`~${G.v.pend.id}-${R.i}-${R.x.st}-${R.x.chain.length}-${R.x.pid}`;
const timer=m=>G.v.opt.time?`<div class="tm"><i style="animation-duration:${G.v.opt.time*m}s"></i></div>`:'';
const orderText=(q,x)=>{const v=G.v,T=esc(v.P[x.pid].name);if(q.key==='draw5')return t('{0} يده فاضية وبيسحب 5',T);if(q.key==='slept')return t('{0} صحى من {1} وبيلعب دوره',T,nq('sleep'));
 return esc(logText(v,{k:'play',a:{p:q.from,k:q.key,...(SELF.includes(q.key)?{}:{q:x.pid}),...(q.take!=null?{c:q.take}:{}),...(q.key==='set'?{g:q.g,set:1}:{})}}))+(x.amt?`: ${M(x.amt)}`:'')};
/* شريط الرد: فوق اليد مباشرة، والبطاقة تنلعب بالسحب لنص الطاولة أو بالضغط */
let byKey='';function strip(R){const e=$('#rb');if(!R||R.x.st!=='win'){e.hidden=true;byKey='';return}const v=G.v,q=v.pend,x=R.x,k=rk(R)+LANG;if(k===byKey&&!e.hidden)return;byKey=k;const top=x.chain.at(-1),mine=!R.by;e.hidden=false;e.className=mine?'me':'';
 const show=top?null:q.key==='set'?v.P[x.pid].L[q.g].map(c=>cardHTML(c,'mini',q.g)):q.take!=null?[cardHTML(q.take,'mini',E.where(v.P[x.pid],q.take))]:null,ask=top?t('ترد عليها؟'):R.by?R.o.some(o=>o.r==='no'||o.r==='iron')?t('تدافع عن {0}؟',esc(v.P[x.pid].name)):t('توقفها؟'):t('تبي ترفض؟');
 e.innerHTML=`${timer(mine?2:1)}<div class="rq">${q.card!=null&&!top?`<button data-big aria-label="${t('كبّر البطاقة')}">${cardHTML(q.card,'mini')}</button>`:''}<p>${top?`${esc(v.P[top.by].name)}: ${nq(top.r)}`:orderText(q,x)}<b>${ask}</b>${q.give!=null&&!top?`<small>${t('ويعطيك بدالها {0}',esc(CARDS[q.give].n))}</small>`:''}</p>${show?`<span class="sw">${show.join('')}</span>`:''}</div><div class="row">${R.o.map((o,i)=>`<button class="btn r" data-o="${i}">${NAMES[o.r].n}${CARDS[o.c].a==='magic'?` (${NAMES.magic.n})`:''}</button>`).join('')}<button class="btn" data-o="x">${top?t('خلاص، مشها'):mine?t('موافق'):t('ما أتدخل')}</button></div><small class="tip">${t('أو اسحب البطاقة اللي تنوّر لنص الطاولة')}</small>`;
 if(e.querySelector('[data-big]'))e.querySelector('[data-big]').onclick=()=>sheet(`<div class="big1">${cardHTML(q.card)}</div>`);
 e.querySelectorAll('[data-o]').forEach(b=>b.onclick=()=>{const o=R.o[b.dataset.o];if(o)react(R,o.r);else send({t:'pass',q:q.id,...(R.by?{}:{i:R.i})})})}
function showPeek(){const k=G.v.peek;sheet(`<h2>${t('أوراق {0}',esc(G.v.P[k.of].name))}</h2><p>${t('لك وحدك، وبنفس ترتيبها في يده.')}</p><div class="pick">${k.cards.map((c,i)=>`<span class="hcn">${cardHTML(c,'hc')}<b>${i+1}</b></span>`).join('')||t('فاضية')}</div>`)}
function table(i){const p=G.v.P[i],u=p.u;sheet(`<h2>${i===G.v.me&&!G.v.spec?t('طاولتك'):t('طاولة {0}',esc(p.name))}${bdP(p)}</h2>${u?`<p data-u="${esc(u)}"></p>`:''}<div class="chips" style="justify-content:center">${flags(p)}${lots(p)}</div><h3>${t('الأراضي ({0} من {1} مجموعات)',E.sets(p),G.v.opt.need)}</h3><div class="pick">${GK.flatMap(g=>(p.L[g]||[]).map(c=>cardHTML(c,'hc',g))).join('')||t('ما عنده أراضي')}</div><h3>${t('البنك')}: ${M(E.sum(p.bank))}</h3><div class="pick">${p.bank.map(c=>cardHTML(c,'hc')).join('')||t('فاضي')}</div>`);uStat($('#sh'))}
function bid(id){const v=G.v,u=v.auc.find(u=>u.id===id),p=v.P[v.me],top=Math.max(0,...u.bids.map(b=>b.amt)),mx=E.sum(p.bank);let n=top+1;const mine=u.by===v.me;
 sheet(`<h2>${NAMES.auction.n}</h2><div class="big1">${cardHTML(u.c)}</div><p>${t('أعلى سعر: {0}. في بنكك {1}.',top?M(top):t('ما فيه'),M(mx))}</p>${v.spec?'':mine?`<p>${t('هذي أرضك. بعد ما تخلص المدة بنسألك تقبل السعر أو ترجعها.')}</p>`:mx<=top?`<p>${t('بنكك ما يكفي تزايد.')}</p>`:`<div class="num"><button class="btn o" id="mi">−</button><span id="nn"></span><button class="btn o" id="pl1">+</button></div><button class="btn y" id="bd">${t('زايد')}</button>`}`);
 if($('#bd')){const up=()=>$('#nn').textContent=M(n);up();$('#mi').onclick=()=>{n=Math.max(top+1,n-1);up()};$('#pl1').onclick=()=>{n=Math.min(mx,n+1);up()};$('#bd').onclick=()=>send({t:'bid',u:id,amt:n})}}
const of=(p,g)=>t('{0} من {1}',E.cnt(p,g),E.size(g)),gb=(p,g,extra)=>`<button class="btn" data-v="${g}" style="background:${GROUPS[g].c};color:${ink(g)}">${GROUPS[g].n} ${extra??`(${of(p,g)})`}</button>`;
function mineCard(c){const v=G.v,p=v.P[v.me],g=E.where(p,c),K=CARDS[c],T=(K.k==='joker'?GK.filter(x=>E.rent(p,x)):K.gs).filter(x=>x!==g),can=!v.spec&&v.cur===v.me&&!v.pend&&v.plays>0&&T.length&&p.K[g]==null;
 sheet(`<div class="big1">${cardHTML(c,'',g)}</div>${can?`<h3>${t('انقلها إلى (تنحسب حركة)')}</h3><div class="acts">${T.map(x=>gb(p,x)).join('')}</div>`:''}`,'turn');on('[data-v]',x=>send({t:'move',c,g:x}))}
const WU={no:'وقت ما أحد يلعب ضدك أو ضد غيرك. بطاقتك تنوّر بالأصفر: اسحبها لنص الطاولة أو اضغطها.',norent:'إذا أحد طلب منك إيجار.',only:'إذا أحد طلب منك فلوس وبنكك ما يكفي.',rev:'إذا أحد طلب منك فلوس.',dbl:'مع بطاقة إيجار، وبيسألك وقتها.',silent:'مع طلب فلوس، وبيسألك وقتها.',change:'وقت الدفع.',cheque:'وقت الدفع.',awake:'إذا أحد نوّمك.',hold:'إذا لاعب يده فاضية وبيسحب 5.',stop:'إذا خصمك لعب بطاقة لمصلحته.'};
const whenUse=k=>`<b>${t('متى تنلعب؟')}</b> ${t(WU[k==='iron'?'no':k]||'وقت ما أحد يلعب ضدك. خلها في يدك.')}`;
function react(R,r){const v=G.v,b={q:v.pend.id,i:R.i};if(r!=='pass')return send({t:'re',r,...b});const L=E.passTo(v,R.x),f=to2=>send({t:'re',r,to2,...b});if(L.length===1)return f(L[0]);if(aim!=null&&L.includes(aim))return f(aim);sheet(`<h2>${t('تحوّلها لمين؟')}</h2><div class="acts">${L.map(j=>`<button class="btn" data-v="${j}">${esc(v.P[j].name)}</button>`).join('')}</div>`,'rx');on('[data-v]',j=>f(+j))}
/* وش أقدر أسوي بهالبطاقة الحين */
function canDo(c){const v=G.v,p=v.P[v.me],K=CARDS[c],free=v.vip&&K.k==='money',my=!v.spec&&v.cur===v.me&&!v.pend&&v.win==null&&(v.plays>0||free);if(!my)return{my,why:v.cur===v.me?v.pend?'ننتظر الرد على حركتك.':'خلصت حركاتك في هالدور.':'مو دورك الحين.'};
 const k=K.k==='act'?K.a:K.k,T=K.k==='land'?K.gs:K.k==='joker'?GK.filter(g=>E.rent(p,g)):[],act=['act','rent','rentany'].includes(K.k),why=act?REACT.includes(k)?whenUse(k):t(E.can(v,v.me,k,K.gs)):'';
 return{my,free,k,T,bank:K.k!=='land',act,why,sets:act&&!why&&(k in BLD||k==='lock')}}
function handCard(c){const R0=mineX(G.v),o0=RX(R0,c);if(o0){const L=R0.o.filter(o=>o.c===c),q=G.v.pend;sheet(`<div class="big1">${cardHTML(c)}</div><p>${orderText(q,R0.x)}</p>${(L.length?L:[o0]).map(o=>`<button class="btn r" data-v="${o.r}">${CARDS[c].a==='magic'?t('العبها كـ{0}',NAMES[o.r].n):t('العبها الحين')}</button>`).join('')}`,'rx');return on('[data-v]',r=>react(R0,r))}
 const v=G.v,p=v.P[v.me],K=CARDS[c],D=canDo(c);let b='';
 if(D.my){if(K.k==='land')b=(K.gs.length===1?'':`<h3>${t('نزّلها في')}</h3>`)+K.gs.map((g,i)=>gb(p,g,K.gs.length>1?`: ${K.ns[i]} (${of(p,g)})`:undefined)).join('');
  else{if(K.k==='joker')b=D.T.length?`<h3>${t('حطه مع')}</h3>${D.T.map(g=>gb(p,g)).join('')}`:`<p>${t('الجوكر ينحط مع مجموعة فيها أرض وحدة على الأقل.')}</p>`;
   else if(D.act)b=D.why?`<p>${D.why}</p>`:`<button class="btn y" id="pl">${t('العبها')}</button>`;
   b+=`<button class="btn" id="bk">${t('حطها في البنك ({0})',M(K.v))}${D.free?t('، بدون حركة'):''}</button>`}}
 else b=`<p>${REACT.includes(K.a)?whenUse(K.a):t(D.why)}</p>`;
 sheet(`<div class="big1">${cardHTML(c)}</div><div class="acts">${b}</div>`,'turn');
 on('[data-v]',g=>send({t:'land',c,g}));if($('#bk'))$('#bk').onclick=()=>send({t:'bank',c});if($('#pl'))$('#pl').onclick=()=>use(c)}

/* ---------- السحب بالإصبع ---------- */
let drag=null,aim=null,aimG=null,noTap=0;
function grab(b,c){b.onclick=()=>{if(Date.now()-noTap<350)return;aim=aimG=null;handCard(c)};
 b.onpointerdown=e=>{if(e.button||drag||G.v.spec)return;const t0=e.pointerType!=='mouse';drag={c,b,x:e.clientX,y:e.clientY,id:e.pointerId,touch:t0,live:false};if(t0)drag.T=setTimeout(()=>drag&&!drag.live&&dragOn(),190)}}
addEventListener('pointermove',e=>{const d=drag;if(!d||e.pointerId!==d.id)return;const dx=e.clientX-d.x,dy=e.clientY-d.y;d.px=e.clientX;d.py=e.clientY;if(!d.live){if(d.touch?dy<-9&&-dy>Math.abs(dx)*.8:Math.hypot(dx,dy)>7)dragOn();else if(d.touch&&Math.abs(dx)>11)return dragEnd();else return}dragMove()});
addEventListener('pointerup',e=>{const d=drag;if(!d||e.pointerId!==d.id)return;if(!d.live)return dragEnd();noTap=Date.now();const z=d.z,c=d.c,D=d.D,R=d.R,moved=d.py!=null&&Math.hypot(d.px-d.x,d.py-d.y)>26;aim=z?.i??null;aimG=z?.g??null;dragEnd();drop(c,z,D,R,moved)});
addEventListener('pointercancel',e=>{if(drag&&e.pointerId===drag.id)dragEnd()});
addEventListener('touchmove',e=>{if(drag?.live)e.preventDefault()},{passive:false});addEventListener('contextmenu',e=>{if(e.target.closest?.('#hand'))e.preventDefault()});
function dragOn(){const d=drag;clearTimeout(d.T);d.live=true;d.px??=d.x;d.py??=d.y;const R=mineX(G.v),r=RX(R,d.c);d.R=r?R:null;d.D=d.R?null:canDo(d.c);d.b.classList.add('up');const g=d.g=document.createElement('div');g.id='ghost';g.innerHTML=cardHTML(d.c);document.body.append(g);
 const Z=d.Z=[],q=$('#game').getBoundingClientRect(),near=$('#mine').getBoundingClientRect(),bk=$('#bank button').getBoundingClientRect(),wide=q.width>=760,hand=$('#hand').getBoundingClientRect(),K=CARDS[d.c];
 const mid={left:q.left+(wide?q.width*.14:6),right:q.right-(wide?q.width*.14:6),top:q.top+(wide?70:46),bottom:near.top-6};
 if(d.R)Z.push({k:'play',r:{...mid,bottom:wide?near.bottom:hand.top-8},s:t('ارمها هنا وترد')});
 else if(d.D.my){if(d.D.T.length||d.D.sets)Z.push({k:'land',r:near,s:d.D.sets?t('على مجموعتك'):t('أراضيك')});if(d.D.bank)Z.push({k:'bank',r:bk,s:t('البنك')+' '+M(K.v)});if(d.D.act)Z.push({k:'play',r:mid,s:d.D.why?t('ما تنفع الحين'):t('العبها'),off:!!d.D.why})}
 const z=$('#dz');z.hidden=false;z.innerHTML=Z.map((o,i)=>`<div class="z ${o.k} ${o.off?'off':''}" data-z="${i}" style="left:${o.r.left-q.left}px;top:${o.r.top-q.top}px;width:${o.r.right-o.r.left}px;height:${o.r.bottom-o.r.top}px"><b>${o.s}</b></div>`).join('');navigator.vibrate?.(12);dragMove()}
function dragMove(){const d=drag,g=d.g,w=g.offsetWidth,h=g.offsetHeight,x=Math.max(4,Math.min(innerWidth-w-4,d.px-w/2)),y=Math.max(4,Math.min(innerHeight-h-4,d.touch?d.py-h*.86:d.py-h*.5));g.style.transform=`translate(${x}px,${y}px)`;const X=d.px,Y=d.py,z=d.Z.find(o=>X>=o.r.left&&X<=o.r.right&&Y>=o.r.top&&Y<=o.r.bottom);d.z=null;
 document.querySelectorAll('.aim').forEach(e=>e.classList.remove('aim'));if(z){d.z={k:z.k,off:z.off};const E1=document.elementsFromPoint(X,Y);if(z.k==='land'){const s=E1.map(e=>e.closest?.('.stk')).find(Boolean);if(s){d.z.g=s.dataset.g;s.classList.add('aim')}}if(z.k==='play'&&!z.off){const s=E1.map(e=>e.closest?.('.seat,.bust')).find(Boolean);if(s){d.z.i=+s.dataset.i;document.querySelectorAll(`[data-i="${s.dataset.i}"]`).forEach(e=>e.classList.add('aim'))}}}
 document.querySelectorAll('#dz .z').forEach((e,i)=>e.classList.toggle('hot',d.Z[i]===z))}
function dragEnd(){const d=drag;if(!d)return;clearTimeout(d.T);drag=null;d.b.classList.remove('up');d.g?.remove();$('#dz').hidden=true;document.querySelectorAll('.aim').forEach(e=>e.classList.remove('aim'))}
function drop(c,z,D,R,moved){const K=CARDS[c];if(R){if(z?.k!=='play')return;const L=R.o.filter(o=>o.c===c);return R.x.st==='wake'?react(R,'awake'):L.length===1?react(R,L[0].r):handCard(c)}
 if(!D.my){if(moved)toast(t(D.why));return}if(!z)return;
 if(z.k==='bank')return send({t:'bank',c});
 if(z.k==='play')return z.off?toast(D.why.replace(/<[^>]*>/g,'')):use(c);
 if(D.sets)return use(c);if(D.T.includes(z.g))return send({t:'land',c,g:z.g});if(D.T.length===1)return send({t:'land',c,g:D.T[0]});handCard(c)}

/* ---------- لعب البطاقة ---------- */
function who(title,ok,fn,not=[]){const v=G.v,L=v.P.map((_,i)=>i).filter(i=>i!==v.me&&!not.includes(i)&&ok(v.P[i]));if(aim!=null&&L.includes(aim)){const a=aim;aim=null;return fn(a)}if(L.length===1)return fn(L[0]);
 sheet(`<h2>${title}</h2><div class="acts">${L.map(i=>`<button class="btn" data-v="${i}">${esc(v.P[i].name)} <small>(${t('بنكه {0}، يده {1}، مجموعاته {2}',E.sum(v.P[i].bank),hn(v.P[i]),E.sets(v.P[i]))})</small></button>`).join('')}</div>`,'turn');on('[data-v]',i=>fn(+i))}
function use(c){const v=G.v,K=CARDS[c];let k=K.k==='act'?K.a:K.k,gs=K.gs;
 if(k==='magic'){sheet(`<h2>${t('وش تبيها تصير؟')}</h2><div class="acts">${MAGIC.filter(m=>!E.can(v,v.me,m)).map(m=>`<button class="btn two2" data-v="${m}">${keyName(m)}<small>${DESC[m==='rentany'?'_rentany':m]}</small></button>`).join('')}</div>`,'turn');return on('[data-v]',m=>flow(c,m,GK,{as:m},1))}
 if(k==='copy')return flow(c,v.last.key,v.last.gs,{},2);flow(c,k,gs,{},1)}
function flow(c,k,gs,base,cost){const v=G.v,p=v.P[v.me],go=o=>{const f={t:'play',c,...base,...o};if(MONEY.includes(k)){const x=p.hand.find(h=>CARDS[h].a==='silent');if(x!=null&&f.sil===undefined&&v.plays>cost+(f.x!=null?1:0))return ask(t('تلعب معها {0}؟',nq('silent')),t('ما أحد يقدر يرفض إلا بـ{0}. تنحسب حركة زيادة.',nq('iron')),()=>send({...f,sil:x}),()=>send(f))}send(f)};
 const ask=(h,d,y,n)=>{sheet(`<h2>${h}</h2><p>${d}</p><button class="btn y" id="y">${t('إيه')}</button><button class="btn" id="n">${t('لا، بدونها')}</button>`,'turn');$('#y').onclick=y;$('#n').onclick=n};
 const pick=(h,L,fn,g)=>{sheet(`<h2>${h}</h2><div class="pick">${L.map(x=>cbtn(x,null,g?.(x))).join('')}</div>`,'turn');on('[data-v]',x=>fn(+x))};
 const land=(h,ok,L)=>who(h,ok,to=>pick(t('أي أرض تبي؟'),L(v.P[to]),take=>k==='swap'?pick(t('وش تعطيه بدالها؟'),E.steal({...p,shield:0,K:{}}),give=>go({to,take,give}),x=>E.where(p,x)):go({to,take}),x=>E.where(v.P[to],x)));
 const own=(h,L)=>{if(L.includes(aimG)){const g=aimG;aimG=null;return go({g})}L.length===1?go({g:L[0]}):(sheet(`<h2>${h}</h2><div class="acts">${L.map(g=>gb(p,g)).join('')}</div>`,'turn'),on('[data-v]',g=>go({g})))};
 if(k==='rent'||k==='rentany'){const L=gs.filter(g=>E.rent(p,g)).sort((a,b)=>E.rent(p,b)-E.rent(p,a)),nx=(g,x)=>k==='rentany'?who(t('مين يدفع؟'),()=>true,to=>go({g,to,...x})):go({g,...x}),dbl=g=>{const x=p.hand.find(h=>CARDS[h].a==='dbl');x!=null&&v.plays>cost?ask(t('تلعب معها {0}؟',nq('dbl')),t('الإيجار يصير {0} بدل {1}، وتنحسب حركة زيادة.',M(E.rent(p,g)*2),M(E.rent(p,g))),()=>nx(g,{x}),()=>nx(g,{})):nx(g,{})};
  if(L.length===1)return dbl(L[0]);sheet(`<h2>${t('إيجار أي منطقة؟')}</h2><div class="acts">${L.map(g=>gb(p,g,`: ${M(E.rent(p,g))}`)).join('')}</div>`,'turn');return on('[data-v]',dbl)}
 if(k in BLD)return own(t('على أي مجموعة؟'),GK.filter(g=>E.full(p,g)));
 switch(k){
  case'take':case'seize':case'swap':return land(t({take:'تاخذ من مين؟',seize:'تصادر من مين؟',swap:'تبدّل مع مين؟'}[k]),q=>E.steal(q).length,q=>E.steal(q));
  case'buy':{const f=q=>E.steal(q).filter(c=>CARDS[c].v<=E.sum(p.bank));return land(t('تشتري من مين؟'),q=>f(q).length,f)}
  case'steal2':return land(t('عينك على مين؟'),q=>E.steal(q,1).length,q=>E.steal(q,1));case'getj':return land(t('جوكر مين؟'),q=>E.jokers(q).length,q=>E.jokers(q));
  case'set':return who(t('تاخذ مجموعة مين؟'),q=>GK.some(g=>E.full(q,g)&&!E.prot(q,g)),to=>{const q=v.P[to],L=GK.filter(g=>E.full(q,g)&&!E.prot(q,g));if(L.length===1)return go({to,g:L[0]});sheet(`<h2>${t('أي مجموعة؟')}</h2><div class="acts">${L.map(g=>gb(q,g,t('كاملة'))).join('')}</div>`,'turn');on('[data-v]',g=>go({to,g}))});
  case'burn':return who(t('بنك مين؟'),q=>q.bank.length,to=>go({to}));
  case'debt':case'sleep':case'one':case'nodraw':return who(t('على مين؟'),()=>true,to=>go({to}));
  case'peek':case'trade':return who(t('مع مين؟'),q=>hn(q),to=>go({to}));
  case'mix':return who(t('اللاعب الأول؟'),q=>hn(q),to=>who(t('اللاعب الثاني؟'),q=>hn(q),to2=>go({to,to2}),[to]));
  case'grab':return who(t('من يد مين؟'),q=>hn(q),to=>{const n=hn(v.P[to]),pk=v.peek?.of===to;sheet(`<h2>${t('اختر بطاقة')}</h2><p>${pk?t('نفس الترتيب اللي شفته قبل شوي.'):t('بدون ما تشوفها.')}</p><div class="pick">${Array.from({length:n},(_,i)=>`<button data-v="${i}" class="hcn" aria-label="${t('بطاقة {0}',i+1)}">${backHTML('hc')}<b>${i+1}</b></button>`).join('')}</div>`,'turn');on('[data-v]',i=>go({to,i:+i}))});
  case'lock':return own(t('تحمي أي مجموعة؟'),GK.filter(g=>E.full(p,g)&&p.K[g]==null));
  case'pick':return pick(`${NAMES.pick.n} (${v.disc.length})`,v.disc.slice().reverse(),take=>go({take}));
  case'back':return pick(t('ترجّع أي بطاقة ليدك؟'),p.bank,take=>go({take}));
  case'auction':return pick(t('تعرض أي أرض؟'),E.steal({...p,shield:0},1),take=>go({take}),x=>E.where(p,x));
  default:go({})}}

/* ---------- الدفع والاختيار ---------- */
function respond(R){const v=G.v,q=v.pend,{x,i}=R,p=v.P[v.me],b={q:q.id,i},key=rk(R),F=`<button class="btn o" id="fd">${t('شوف الطاولة أول')}</button>`,why=t('بسبب {0}.',keyName(q.key));
 const wire=()=>{$('#fd').onclick=()=>{hide();fold=key}};
 if(x.st==='pay'){const as=E.payable(p,x),real=k=>E.card(p,k)!=null,S=new Set(E.sum(as)<=x.amt?as:AI.pay(v,p,x)),to=esc(v.P[x.to??q.from].name);
  sheet(`<h2>${t('ادفع {0} لـ{1}',M(x.amt),to)}</h2><p>${why} ${t('اخترنا لك أوفر دفعة، وتقدر تغيّرها.')}${x.bank?' '+t('من البنك بس.'):''}</p><div class="pick">${as.map(c=>cbtn(c,S.has(c),p.bank.includes(c)?undefined:E.where(p,c))).join('')}</div><button class="btn y" id="ok"></button>${real('change')?`<button class="btn r" id="chg"></button>`:''}${real('cheque')?`<button class="btn r" id="chq">${NAMES.cheque.n}: ${t('ما أدفع شي')}</button>`:''}${F}`,key,false);
  const up=()=>{const a=[...S],n=E.sum(a),k=n>=x.amt||a.length===as.length;$('#ok').textContent=t('ادفع {0}',M(n));$('#ok').disabled=!k;if($('#chg')){$('#chg').textContent=NAMES.change.n+': '+(n>x.amt?t('ادفع ويرجع لك {0}',M(n-x.amt)):t('اختر أكثر من المطلوب'));$('#chg').disabled=n<=x.amt}};up();
  on('.pick button',(c,z)=>{c=+c;S.has(c)?S.delete(c):S.add(c);z.setAttribute('aria-pressed',S.has(c));up()});$('#ok').onclick=()=>send({t:'pay',cards:[...S],...b});if($('#chg'))$('#chg').onclick=()=>send({t:'pay',cards:[...S],use:'change',...b});if($('#chq'))$('#chq').onclick=()=>send({t:'pay',cards:[],use:'cheque',...b});return wire()}
 if(x.st==='give'){sheet(`<h2>${t('عط {0} أرض',esc(v.P[q.from].name))}</h2><p>${why} ${t('أنت تختار.')}</p><div class="pick">${E.steal(p).map(c=>cbtn(c,null,E.where(p,c))).join('')}</div>${F}`,key,false);on('.pick button',c=>send({t:'give',c:+c,...b}));return wire()}
 if(x.st==='auc'){const u=v.auc.find(u=>u.id===q.u);sheet(`<h2>${t('خلص المزاد')}</h2><div class="big1">${cardHTML(u.c)}</div><p>${t('أعلى سعر {0} من {1}',M(q.bid.amt),esc(v.P[q.bid.pid].name))}</p><button class="btn y" id="y">${t('بعتها')}</button><button class="btn" id="n">${t('لا، برجّع أرضي')}</button>${F}`,key,false);$('#y').onclick=()=>send({t:'auc',ok:1,...b});$('#n').onclick=()=>send({t:'auc',ok:0,...b});return wire()}
 if(x.st==='wake'){sheet(`<h2>${t('عليك {0}',nq('sleep'))}</h2><p>${t('عندك {0}. تلعبها وتاخذ دورك؟',nq('awake'))}</p><button class="btn y" id="y">${NAMES.awake.n}</button><button class="btn" id="k">${t('خله يروح')}</button>${F}`,key,false);$('#y').onclick=()=>send({t:'re',r:'awake',...b});$('#k').onclick=()=>send({t:'pass',...b});return wire()}}
function over(){const v=G.v,w=v.P[v.win];score(v);if(shKey==='over')return;const m=C?.me&&!v.spec?tot(C.me):null;
 sheet(`<div class="wn">${faceP(w,'laugh')}</div><h2>${v.win===v.me&&!v.spec?t('مبروك! الفوز لك'):t(w.f?'فازت {0}':'فاز {0}',esc(w.name))}</h2><p>${t('{0} مجموعات بعد {1} دور.',v.opt.need,v.turn)}${m?`<br>${t('سجلك')}: ${t('فاز {0} من {1}',m.w,m.g)} (${pct(m)})`:''}</p>${m?`${gainI?.g===v.gid?`<div class="gx">${t('+{0} نقطة',gainI.x)}</div>`:''}${bar(C.me)}${gainI?.g===v.gid&&gainI.b>gainI.a?upHTML(gainI.a,gainI.b):''}`:''}<div class="pick">${GK.filter(g=>E.full(w,g)).flatMap(g=>w.L[g].map(c=>cardHTML(c,'mini',g))).join('')}</div>${G.s?`<button class="btn y" id="ag">${t('لعبة جديدة')}</button>`:`<p>${t('ننتظر صاحب الغرفة يبدأ لعبة جديدة.')}</p>`}<button class="btn o" id="hm">${t('الرئيسية')}</button>`,'over',false);
 if($('#ag'))$('#ag').onclick=()=>{hide();const o=G.s.P.map(p=>p.off);G.s=E.create(G.s.P.map(p=>({name:p.name,bot:p.bot,av:p.av,f:p.f,u:p.u})),G.s.opt);G.s.gid=gid();lastSay=0;G.s.P.forEach((p,i)=>{if(o[i])p.off=1});G.s.ver=v.ver+1;play()};$('#hm').onclick=()=>{leave();ls.set('qd5-host',null);home()}}
if(window.QD_FAST)window.QD={get G(){return G},send,AI,E,play,opt};
C?.start();lang(opt.lang);home();if(ONLINE&&/^#[A-Za-z0-9]{5}$/.test(location.hash))lobbyIn(location.hash.slice(1));
}

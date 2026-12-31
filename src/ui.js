{
const $=q=>document.querySelector(q),esc=s=>String(s).replace(/[&<>"']/g,c=>`&#${c.charCodeAt(0)};`);
const ls={get(k){try{return JSON.parse(localStorage.getItem(k))}catch(e){return null}},set(k,v){try{v==null?localStorage.removeItem(k):localStorage.setItem(k,JSON.stringify(v))}catch(e){}}};
const ss={get(k){try{return sessionStorage.getItem(k)}catch(e){return null}},set(k,v){try{sessionStorage.setItem(k,v)}catch(e){}}};
const nm=s=>String(s||'').replace(/\s+/g,' ').trim().slice(0,14),gid=()=>Math.random().toString(36).slice(2,10);
const AV=[...NPC,ME],HUMAN=[18,...NPC.keys()],face=(i,e)=>CH(AV[i]?i:18,e||'calm'),shuf=a=>{for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a};
const nn=i=>LANG==='en'?NPC[i].e:NPC[i].n,bots=(L,lv)=>L.map(i=>({name:nn(i),f:NPC[i].f||0,av:i,bot:lv}));
let opt=Object.assign({n:3,lv:3,name:'',need:3,lim:0,time:12,ts:0,av:18,foes:[],st:0,lang:'ar',night:0,fx:1,pub:1,mute:0},ls.get('qd3-opt')||{});if(opt.v!==5){opt.v=5;if(opt.time===8)opt.time=12}
const saveOpt=()=>ls.set('qd3-opt',opt);
let G=null,botT=0,winT=0,winSig='',fold='',shKey='',peekSeen=0;const C=ONLINE?Cloud:null;
const I=(d,x='')=>`<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" ${x}>${d}</svg>`;
const IC={chat:I('<path d="M4 5h16v11H10l-5 4v-4H4z"/>'),log:I('<path d="M8 6h12M8 12h12M8 18h12M4 6h.01M4 12h.01M4 18h.01"/>'),rules:I('<path d="M5 4h11a3 3 0 0 1 3 3v13H8a3 3 0 0 1-3-3zM5 17a3 3 0 0 1 3-3h11"/>'),set:I('<circle cx="12" cy="12" r="3.2"/><path d="M12 3v3M12 18v3M3 12h3M18 12h3M5.600 5.600l2.200 2.200M16.200 16.200l2.200 2.200M18.400 5.600l-2.200 2.200M7.800 16.200l-2.200 2.200"/>'),out:I('<path d="M10 4H5v16h5M14 8l4 4-4 4M18 12H9"/>'),moon:I('<path d="M20 14.500A8.500 8.500 0 1 1 9.500 4a7 7 0 0 0 10.500 10.500z"/>'),sun:I('<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M2 12h2M20 12h2M5 5l1.400 1.400M17.600 17.600L19 19M19 5l-1.400 1.400M6.400 17.600L5 19"/>'),eye:I('<path d="M2 12s4-6.500 10-6.500S22 12 22 12s-4 6.500-10 6.500S2 12 2 12z"/><circle cx="12" cy="12" r="2.800"/>'),user:I('<circle cx="12" cy="8" r="4"/><path d="M4 21c.8-4.500 4-6.500 8-6.500s7.200 2 8 6.500"/>'),x:I('<path d="M6 6l12 12M18 6L6 18"/>'),send:I('<path d="M12 19V5M6 11l6-6 6 6"/>')};

/* ---------- لوحات ---------- */
function sheet(html,key='x',close=true){shKey=key;$('#sh').innerHTML=html+(close?`<button class="btn o" data-x>${t('رجوع')}</button>`:'');$('#ov').hidden=false;$('#sh').scrollTop=0}
function hide(){$('#ov').hidden=true;shKey=''}
$('#ov').addEventListener('click',e=>{if(e.target.closest('[data-x]')||(e.target.id==='ov'&&$('#sh [data-x]')))hide()});
function on(sel,fn){document.querySelectorAll('#sh '+sel).forEach(b=>b.onclick=()=>fn(b.dataset.v,b))}
let tt;function toast(s){const e=$('#toast');e.textContent=s;e.hidden=false;clearTimeout(tt);tt=setTimeout(()=>e.hidden=true,2600)}
const SEP=()=>LANG==='en'?', ':'، ';
const cbtn=(c,p,g)=>`<button data-v="${c}" ${p!=null?`aria-pressed="${p}"`:''} aria-label="${esc(CARDS[c].n)}">${cardHTML(c,'hc',g)}</button>`;

/* ---------- اللغة والثيم والطاولات ---------- */
const HS=new Stage($('#hst'),1),GS=new Stage($('#gst'),0),stNow=()=>G?G.v?.opt.st??G.s?.opt.st??G.st??0:opt.st;
function look(){Stage.off=!opt.fx;document.body.classList.toggle('night',!!opt.night);theme();const g=!$('#game').hidden,s=stNow(),k=STG[s]?.[0]||'maj';document.body.dataset.s=k;(g?GS:HS).set(s);(g?HS:GS).run(false);(g?GS:HS).run(!document.hidden)}
document.addEventListener('visibilitychange',look);addEventListener('resize',()=>{HS.size();GS.size()});
function lang(l){opt.lang=l;saveOpt();setLang(l);const h=document.documentElement;h.lang=l;h.dir=l==='en'?'ltr':'rtl';const n=t('قطيفي ديل');document.title=n;$('#ttl').textContent=$('#ttl2').textContent=n;document.querySelectorAll('[data-t]').forEach(e=>e.textContent=t(e.dataset.t));$('#me').placeholder=t('اللاعب');$('#flash').textContent=t('دورك!');
 for(const[id,ic,s]of[['t-chat','chat','الشات'],['t-log','log','وش صار؟'],['t-rul','rules','القوانين'],['t-set','set','الإعدادات'],['t-out','out','خروج']]){$('#'+id).innerHTML=IC[ic]+(ic==='chat'?'<i hidden></i>':'');$('#'+id).setAttribute('aria-label',t(s));$('#'+id).title=t(s)}
 $('#lng').textContent=l==='en'?'العربية':'English';$('#lng').lang=l==='en'?'ar':'en';$('#myav').setAttribute('aria-label',t('غيّر شخصيتك'))}
$('#lng').onclick=()=>{lang(opt.lang==='en'?'ar':'en');home()};$('#thm').onclick=()=>{opt.night=opt.night?0:1;saveOpt();look();tools()};
function tools(){$('#thm').innerHTML=opt.night?IC.sun:IC.moon;$('#thm').setAttribute('aria-label',t(opt.night?'الثيم العادي':'الثيم الليلي'));const m=C?.me;$('#acc').innerHTML=(m?bdg(lvOf(m)):IC.user)+`<span>${m?esc(m.n):t('سجل حسابك')}</span>`;$('#acc').hidden=!C?.on;
 const l=$('#live');l.hidden=!C?.live;if(C?.live)l.innerHTML=`<i></i><b>${t('{0} متصل الحين',C.online)}</b><span>${t('غرف: {0}',C.rooms.length)}</span><em>${t('شوف الغرف')}</em>`}
const stagePick=(sel,k='st')=>`<div class="seg wide"><span>${t('الطاولة')}</span><div class="sts">${STG.map(([s,n],i)=>`<button data-k="${k}" data-v="${i}" aria-pressed="${sel===i}" data-s="${s}"><i class="th"></i>${t(n)}</button>`).join('')}</div></div>`;
function settings(){const B=(k,v,s)=>`<button data-k="${k}" data-v="${v}" aria-pressed="${(k==='lang'?opt.lang==='en':!!opt[k])===!!v}">${s}</button>`;
 sheet(`<h2>${t('الإعدادات')}</h2><div class="opts"><div class="seg"><span>${t('الإضاءة')}</span><div>${B('night',0,t('عادي'))}${B('night',1,t('ليلي هادئ'))}</div></div>${thPick()}<div class="seg"><span>${t('اللغة')}</span><div>${B('lang',0,'العربية')}${B('lang',1,'English')}</div></div><div class="seg"><span>${t('حركة الخلفية')}</span><div>${B('fx',1,t('شغالة'))}${B('fx',0,t('موقفة'))}</div></div>${G&&G.room?`<div class="seg"><span>${t('الشات')}</span><div>${B('mute',0,t('شغال'))}${B('mute',1,t('مكتوم'))}</div></div>`:''}${G&&G.mode!=='guest'&&G.mode!=='spec'?stagePick(stNow()):''}</div>`,'set');wireTh(()=>{if(G?.v)draw();settings()});
 document.querySelectorAll('#sh [data-k]').forEach(b=>b.onclick=()=>{const k=b.dataset.k,v=+b.dataset.v;if(k==='lang')lang(v?'en':'ar');else{opt[k]=v;saveOpt()}if(k==='st'&&G?.s){G.s.opt.st=v;G.s.ver++}look();settings();if(k==='st')play();else if(G?.v)draw();const h=shKey;if(h!=='set')settings()})}

/* ---------- الخيارات ---------- */
const LVN=['سهل جداً','سهل','عادي','صعب','محترف'],lvPick=()=>`<div class="seg wide"><span>${t('مستوى الكمبيوتر')}</span><div>${LVN.map((s,i)=>`<button data-k="lv" data-v="${i+1}" aria-pressed="${opt.lv===i+1}">${t(s)}</button>`).join('')}</div></div>`;
const optHTML=(n,tk='time')=>{const o=[3,4];if(n===2)o.push(6);const B=(k,v,s)=>`<button data-k="${k}" data-v="${v}" aria-pressed="${opt[k]===v}">${s}</button>`;
 return`<div class="seg"><span>${t('مجموعات الفوز')}</span><div>${o.map(v=>B('need',v,v)).join('')}</div></div><div class="seg"><span>${t('الزايد عن 7 أوراق')}</span><div>${B('lim',0,t('يبقى معك'))}${B('lim',1,t('ينسحب'))}</div></div><div class="seg"><span>${t('مهلة الرد بالثواني')}</span><div>${B(tk,8,'8')}${B(tk,12,'12')}${B(tk,20,'20')}${B(tk,0,t('مفتوحة'))}</div></div>`};
function wireOpt(root,again){root.querySelectorAll('[data-k]').forEach(b=>b.onclick=()=>{opt[b.dataset.k]=+b.dataset.v;saveOpt();again()})}
const gameOpt=(n,tk='time')=>({need:opt.need===6&&n>2?3:opt.need,lim:opt.lim,time:opt[tk],st:opt.st});

/* ---------- الرئيسية ---------- */
function home(){clearTimeout(botT);clearTimeout(winT);winSig='';G=null;hide();$('#chat').hidden=true;$('#game').hidden=true;$('#home').hidden=false;lastCur=null;lastSay=0;C?.room(null);C?.where(0);C?.watch(true);seg();const sv=ls.get('qd5-save'),hs=ONLINE&&ls.get('qd5-host');$('#cont').hidden=!(sv||hs);$('#cont').textContent=hs?t('ارجع لغرفتك {0}',hs.code):t('كمّل آخر لعبة')}
$('#me').oninput=()=>{opt.name=nm($('#me').value);saveOpt()};
function seg(){$('#me').value=opt.name;if(opt.need===6&&opt.n>1)opt.need=3;$('#lvl').innerHTML=lvPick();$('#stg').innerHTML=stagePick(opt.st);$('#rulesopt').innerHTML=optHTML(opt.n+1,'ts');look();tools();foes();meFace();document.querySelectorAll('#home .seg button').forEach(b=>b.setAttribute('aria-pressed',opt[b.dataset.k]==b.dataset.v));wireOpt($('#home'),seg)}
function foes(){let L=(opt.foes||[]).filter(i=>NPC[i]&&i!==opt.av);if(L.length<5)L.push(...shuf([...NPC.keys()].filter(i=>i!==opt.av&&!L.includes(i))).slice(0,5-L.length));opt.foes=L;saveOpt();
 $('#foes').innerHTML=`<div class="fl">${L.slice(0,opt.n).map((i,j)=>`<button data-j="${j}" aria-label="${t('غيّر {0}',nn(i))}">${face(i,IDLE[i])}<b>${nn(i)}</b></button>`).join('')}</div><button id="mixf" class="lnk">${t('خصوم غيرهم')}</button>`;
 document.querySelectorAll('#foes [data-j]').forEach(b=>b.onclick=()=>cast(t('اختر الخصم'),[...NPC.keys()].filter(i=>i!==opt.av),i=>{const j=+b.dataset.j,k=opt.foes.indexOf(i);if(k>=0)opt.foes[k]=opt.foes[j];opt.foes[j]=i;foes()}));
 {const l=L.slice(0,opt.n),n=l.length;$('#hb').innerHTML=l.map((i,k)=>`<span style="left:${50+(n>1?(k/(n-1)-.5)*(n>3?80:58):0)}%;--d:${n>1?Math.abs(k/(n-1)-.5)*2:0}">${face(i,IDLE[i])}</span>`).join('');hbFit()}
 $('#mixf').onclick=()=>{opt.foes=[];foes()}}
/* شخصيات الرئيسية تقعد على حافة الطاولة مهما كان مقاس الشاشة */
function hbFit(){const P=$('#home .pic'),f=$('#home .pic .felt'),h=$('#hb');if(!P||!P.clientWidth)return;const a=f.getBoundingClientRect(),b=h.getBoundingClientRect(),rx=a.width/2,ry=a.height/2,cx=a.left+rx,cy=a.top+ry;
 h.querySelectorAll('span').forEach(s=>{const x=b.left+b.width*parseFloat(s.style.left)/100,k=Math.min(.98,Math.abs(x-cx)/rx),y=cy-ry*Math.sqrt(1-k*k);s.style.bottom=(b.bottom-y-a.height*.045)+'px'})}
addEventListener('resize',()=>{if(!$('#home').hidden)hbFit()});
function cast(h,L,fn){sheet(`<h2>${h}</h2><div class="cast">${L.map(i=>`<button data-v="${i}">${face(i,IDLE[i])}<b>${i===18?t('أنت'):nn(i)}</b></button>`).join('')}</div>`);on('[data-v]',i=>{hide();fn(+i)})}
$('#myav').onclick=()=>C?.me?editor():cast(t('اختر شخصيتك'),HUMAN,i=>{opt.av=i;C?.avatar(i);seg()});
$('#solo').onclick=()=>{const s=E.create([{name:nm(opt.name)||t('اللاعب'),...meP(),f:myF()},...bots(opt.foes.slice(0,opt.n),opt.lv)],gameOpt(opt.n+1,'ts'));s.gid=gid();G={mode:'solo',s};play()};
$('#cont').onclick=()=>{const h=ONLINE&&ls.get('qd5-host');if(h)return hostRoom(h);const s=ls.get('qd5-save');if(s){G={mode:'solo',s};play()}};
$('#rul').onclick=$('#t-rul').onclick=rules;$('#t-set').onclick=settings;$('#live').onclick=()=>rooms();$('#acc').onclick=()=>account();
$('#t-log').onclick=()=>sheet(`<h2>${t('وش صار؟')}</h2><div class="log">${G.v.log.slice().reverse().map(l=>`<p>${esc(logText(G.v,l))}</p>`).join('')}</div>`);
$('#t-out').onclick=()=>{sheet(`<h2>${G.mode==='spec'?t('توقف المشاهدة؟'):t('تطلع من اللعبة؟')}</h2><p>${G.mode==='spec'?t('تقدر ترجع لها من قائمة الغرف.'):G.mode==='solo'?t('اللعبة محفوظة وتقدر تكملها بعدين.'):G.mode==='host'?t('أنت صاحب الغرفة، واللعب يوقف عند الكل لين ترجع.'):t('الكمبيوتر يلعب مكانك لين ترجع بنفس الاسم والرمز.')}</p><button class="btn r" id="q">${t('اطلع')}</button>`);$('#q').onclick=()=>{leave();home()}};
function leave(){if(G?.room){clearInterval(G.hb);if(G.mode!=='host')G.room.send('h',{k:'bye',c:G.cid});const r=G.room;setTimeout(()=>r.end(),300)}}
function rules(){const reg=GK.map(g=>`<span class="chip" style="background:${GROUPS[g].c};color:${ink(g)};display:inline-block;margin:2px">${GROUPS[g].n} ${E.size(g)}</span>`).join(' ');
 sheet(`<h2>${t('قوانين قطيفي ديل')}</h2><div class="rules">${RULES[LANG]()}${Object.entries(TY).filter(([k])=>k!=='rent').map(([k,[n,c]])=>`<h3><i class="dot" style="background:${c}"></i>${t(n)}</h3>${Object.keys(NAMES).filter(x=>NAMES[x].t===k).map(x=>`<p><b>${NAMES[x].n}:</b> ${DESC[x]}</p>`).join('')}`).join('')}<h3>${t('المناطق وحجم كل مجموعة')}</h3><p>${reg}</p></div>`)}

/* ---------- الحساب والإحصائيات ---------- */
const pct=a=>a?.g?Math.round(a.w/a.g*100)+'%':'-',tot=m=>({g:(m?.s?.g||0)+(m?.o?.g||0),w:(m?.s?.w||0)+(m?.o?.w||0)});
const statHTML=m=>{const R=(n,a)=>`<tr><th>${n}</th><td>${a?.g||0}</td><td>${a?.w||0}</td><td>${(a?.g||0)-(a?.w||0)}</td><td><b>${pct(a)}</b></td></tr>`;return`<table class="stat"><tr><td></td><td>${t('لعب')}</td><td>${t('فاز')}</td><td>${t('خسر')}</td><td>${t('نسبة الفوز')}</td></tr>${R(t('أونلاين'),m.o)}${R(t('ضد الكمبيوتر'),m.s)}${R(t('المجموع'),tot(m))}</table>`};
function account(mode){const m=C.me;if(m){sheet(`<div class="wn">${faceP(meP(),'happy')}</div><h2>${esc(m.n)}</h2><div class="lvh">${bdg(lvOf(m),'big')}<em><b>${t('لفل {0}',lvOf(m))}</b> ${BDG[lvOf(m)-1][LANG==='en'?1:0]}${bar(m)}</em></div><div class="duo"><button class="btn y" id="ede">${t('صمم شخصيتك')}</button><button class="btn" id="rwd">${t('المكافآت')}</button></div>${statHTML(m)}<p>${t('تنحسب اللعبة لما تخلص. اللي تطلع منها قبل النهاية ما تنحسب.')}</p><button class="btn o" id="so">${t('سجل خروج')}</button>`,'acc');$('#ede').onclick=()=>{ED=null;editor()};$('#rwd').onclick=rewards;$('#so').onclick=async()=>{await C.out();hide();tools()};return}
 const neu=mode!=='in';sheet(`<h2>${neu?t('حساب جديد'):t('دخول')}</h2><p>${neu?t('سجل عشان نحسب لك كم لعبت وكم فزت.'):t('ادخل بحسابك السابق.')}</p><form id="af"><label>${t('اسم اللاعب')}<input id="an" maxlength="14" value="${esc(opt.name)}" autocomplete="username"></label><label>${t('كلمة السر')}<input id="ap" type="password" maxlength="40" autocomplete="${neu?'new-password':'current-password'}"></label>${neu?`<p class="hint">${t('لا تستخدم كلمة سر حساب ثاني لك. واحفظها، لأن ما فيه طريقة نرجعها لك.')}</p>`:''}<button class="btn y" id="ag1">${neu?t('سجل'):t('ادخل')}</button></form><button class="lnk dk" id="sw">${neu?t('عندي حساب'):t('ما عندي حساب')}</button>`,'acc');
 $('#sw').onclick=()=>account(neu?'in':'new');$('#af').onsubmit=async e=>{e.preventDefault();const n=nm($('#an').value),p=$('#ap').value;if(!n)return toast(t('اكتب اسمك أول'));if(p.length<6)return toast(t('كلمة السر 6 خانات أو أكثر.'));$('#ag1').disabled=true;const w=await C.join(n,p,opt.av,neu);if($('#ag1'))$('#ag1').disabled=false;if(w)return toast(t(w));opt.name=C.me?.n||n;if(C.me&&AV[C.me.av])opt.av=C.me.av;saveOpt();seg();neu?editor():account()}}
/* نحسب النتيجة مرة وحدة لكل لعبة */
let gainI=null;function score(v){if(!C?.me||v.spec||!v.gid||ls.get('qd5-sc')===v.gid)return;ls.set('qd5-sc',v.gid);const a=lvOf(C.me),x=xpOf(C.me);C.score(G.mode==='solo'?'s':'o',v.win===v.me);gainI={g:v.gid,a,b:lvOf(C.me),x:xpOf(C.me)-x};if(PU[C.uid])PU[C.uid].t=0}

/* ---------- قائمة الغرف ---------- */
function rooms(){if(!C)return;const L=C.rooms;sheet(`<h2>${t('الغرف')}</h2><p>${t('{0} متصل الحين',C.online)}${SEP()}${t('غرف: {0}',L.length)}</p>${L.length?`<ul class="ppl">${L.map(r=>`<li>${faceP(r,idleOf(r))}<em>${esc(r.h)}${bdP(r)}<small>${r.p?t('يلعبون الحين'):t('ينتظرون لاعبين')}${SEP()}${t('لاعبين: {0}',r.n)}${r.w?`${SEP()}${t('يتابعون: {0}',r.w)}`:''}${SEP()}${t(STG[r.st]?.[1]||'المجلس')}</small></em>${r.c?r.p?`<button class="btn sm" data-w="${esc(r.c)}">${t('تابع')}</button>`:r.n<6?`<button class="btn y sm" data-j="${esc(r.c)}">${t('ادخل')}</button>`:`<span>${t('مليانة')}</span>`:`<span>${t('خاصة')}</span>`}</li>`).join('')}</ul>`:`<p class="hint">${t('ما فيه غرف مفتوحة الحين. سوّ غرفة وبتطلع هنا.')}</p>`}<button class="btn y" id="nr">${t('سوّ غرفة جديدة')}</button>`,'rooms');
 $('#nr').onclick=()=>lobbyIn();document.querySelectorAll('#sh [data-w]').forEach(b=>b.onclick=()=>guestRoom(b.dataset.w,nm(opt.name)||t('زائر'),1));document.querySelectorAll('#sh [data-j]').forEach(b=>b.onclick=()=>{const n=nm(opt.name);n?guestRoom(b.dataset.j,n):lobbyIn(b.dataset.j)})}
C?.sub(()=>{if(G)return;const n=C.live?C.rooms.length+'|'+C.online+'|'+JSON.stringify(C.rooms.map(r=>[r.id,r.n,r.p,r.w,r.st])):'';tools();if(shKey==='rooms'&&rooms.k!==n){const y=$('#sh').scrollTop;rooms();$('#sh').scrollTop=y}rooms.k=n});

/* ---------- الأونلاين ---------- */
$('#online').onclick=()=>{if(!ONLINE)return sheet(`<h2>${t('الأونلاين في الموقع')}</h2><p>${t('هالصفحة ما تسمح بالاتصال بين الأجهزة. افتح qatifi-deal.web.app والأونلاين شغال فيه.')}</p>`);lobbyIn(location.hash.slice(1))};
const seatsRe=()=>{if(G?.mode==='host'&&!G.s){G.lk='';hostLobby()}else if(G?.lob&&!G.v)G.lob();else if(!G&&shKey==='rooms')rooms();else if(!G&&shKey==='acc'&&C.me)account()};
function lobbyIn(code=''){code=code.toUpperCase().replace(/[^A-Z0-9]/g,'').slice(0,5);
 sheet(`<h2>${t('العب مع أصحابك')}</h2><label>${t('اسمك')}<input id="nme" maxlength="14" value="${esc(opt.name)}" autocomplete="off"></label><label>${t('رمز الغرفة')}<input id="cde" maxlength="5" value="${code}" autocomplete="off" autocapitalize="characters" dir="ltr" placeholder="ABC34"></label><button class="btn y" id="jn">${t('ادخل الغرفة')}</button><p>${t('أو')}</p><button class="btn" id="mk">${t('سوّ غرفة جديدة')}</button>${C?.live?`<button class="btn o" id="lr">${t('شوف الغرف')} (${C.rooms.length})</button>`:''}`,'lob');
 const name=()=>{const n=nm($('#nme').value);if(!n){toast(t('اكتب اسمك أول'));$('#nme').focus();return}opt.name=n;saveOpt();return n};if($('#lr'))$('#lr').onclick=rooms;
 $('#mk').onclick=()=>{const n=name();if(n)hostRoom({code:newCode(),seats:[{name:n,...meP(),f:myF()}]})};
 $('#jn').onclick=()=>{const n=name(),c=$('#cde').value.toUpperCase().replace(/[^A-Z0-9]/g,'');if(!n)return;if(c.length!==5)return toast(t('الرمز 5 خانات'));guestRoom(c,n)}}
function wake(){try{navigator.wakeLock?.request('screen').catch(()=>{})}catch(e){}}
document.addEventListener('visibilitychange',()=>{if(!document.hidden&&G?.room)wake()});
function hostRoom(h){G={mode:'host',code:h.code,seats:h.seats,s:h.s||null,ack:{},sp:new Map(),ch:h.ch||[],cr:{}};wake();C?.where(2);const g=G;g.seats.forEach(x=>x.last=Date.now());
 g.pub=()=>{if(G!==g||!C)return;C.room({h:nm(g.seats[0].name)||'?',av:g.seats[0].av,c:opt.pub?g.code:'',n:g.seats.length,p:g.s?1:0,st:g.s?g.s.opt.st||0:opt.st,w:Math.min(50,g.sp.size)})};
 g.say=(i,x)=>{x=String(x||'').replace(/\s+/g,' ').trim().slice(0,120);if(!x)return;const m={k:'chat',f:i,n:g.seats[i].name,x,d:rid()};g.ch=g.ch.concat(m).slice(-40);g.seats.forEach((s,j)=>{if(j&&s.cid)g.room.send(s.cid,m)});chatIn(m)};
 g.room=new Room(g.code,'h',true,m=>{if(G!==g||typeof m.c!=='string')return;
  if(m.k==='spec'){const o=g.sp.get(m.c);if(!o&&(!opt.pub||g.sp.size>=30))return g.room.send(m.c,{k:'no',w:'الغرفة خاصة'});g.sp.set(m.c,{t:Date.now(),pk:m.pk});if(!o){g.pub();eye()}return pushW(m.c)}
  if(g.sp.has(m.c)){if(m.k==='bye'){g.sp.delete(m.c);g.pub();eye()}return}
  let i=g.seats.findIndex(x=>x.cid===m.c);
  if(m.k==='join'){const n=nm(m.n)||t('لاعب'),u=typeof m.u==='string'?m.u.slice(0,40):null;if(i<0&&g.s)i=g.seats.findIndex((x,j)=>j&&!x.bot&&(x.u?x.u===u:x.name===n)&&Date.now()-x.last>9000);
   if(i<0){if(g.out?.has(m.c))return g.room.send(m.c,{k:'no',w:'صاحب الغرفة طلعك منها'});if(g.s)return g.room.send(m.c,{k:'no',w:'اللعبة بدأت',s:opt.pub?1:0});if(g.seats.length>=6)return g.room.send(m.c,{k:'no',w:'الغرفة مليانة'});
    let z=n,k=2;while(g.seats.some(x=>x.name===z))z=n.slice(0,12)+' '+k++;{const av=AV[m.av]?m.av|0:18;g.seats.push({cid:m.c,name:z,last:Date.now(),av,f:u?(m.f?1:0):AV[av].f||0,u})};i=g.seats.length-1}
   if(g.seats[i].cid!==m.c||g.seats[i].pk!==m.pk){g.seats[i].cid=m.c;if(typeof m.pk==='string')g.seats[i].pk=m.pk;g.room.send(m.c,{k:'chats',L:g.ch.slice(-20)})}}
  if(i<1)return;const x=g.seats[i];x.last=Date.now();if(g.s&&g.s.P[i].off){g.s.P[i].off=0;g.s.ver++;play()}
  if(m.k==='bye'){if(g.s){x.last=0;tick()}else{g.seats.splice(i,1);g.push();hostLobby()}return}
  if(m.k==='chat'){const w=Date.now();if(g.cr[m.c]>w-700)return;g.cr[m.c]=w;return g.say(i,m.x)}
  if(m.k==='act'&&g.s&&g.ack[m.c]!==m.a){g.ack[m.c]=m.a;let e;try{e=E.act(g.s,i,m.d)}catch(_){e='حركة غير صحيحة'}if(e)g.room.send(m.c,{k:'err',w:e});play();return}
  push(i);if(!g.s)hostLobby()},()=>{if(G===g){g.s?netbar():hostLobby()}});
 function tick(){if(G!==g)return;const now=Date.now();let ch=0,sp=g.sp.size;for(const[c,o]of g.sp)if(now-o.t>16000)g.sp.delete(c);if(sp!==g.sp.size){eye()}g.pub();if(g.s)g.seats.forEach((x,i)=>{if(i&&!x.bot&&now-x.last>30000&&!g.s.P[i].off){g.s.P[i].off=1;g.s.ver++;ch=1;E.say(g.s,'off',{p:i})}});else{const n=g.seats.length;g.seats=g.seats.filter((x,i)=>!i||x.bot||now-x.last<25000);if(n!==g.seats.length)hostLobby()}
  ch?play():g.push()}
 const lob=i=>({k:'lob',p:g.seats.map(x=>x.name),av:g.seats.map(x=>x.av),u:g.seats.map(x=>x.u||null),b:g.seats.map(x=>x.bot||0),me:i,o:gameOpt(g.seats.length)});
 g.hb=setInterval(tick,4000);g.push=()=>{g.seats.forEach((_,i)=>push(i));for(const c of g.sp.keys())pushW(c)};
 function push(i){const x=g.seats[i];if(!x?.cid)return;if(g.s){const v=E.view(g.s,i);v.log=v.log.slice(-14);v.w=g.sp.size;g.room.send(x.cid,{k:'view',v,a:g.ack[x.cid]},x.pk)}else g.room.send(x.cid,lob(i))}
 function pushW(c){if(g.s){const v=E.view(g.s,-1);v.log=v.log.slice(-14);v.w=g.sp.size;g.room.send(c,{k:'view',v},g.sp.get(c)?.pk)}else g.room.send(c,lob(-1))}
 g.pub();chatIcon();if(g.s)play();else hostLobby()}
const uStat=async root=>{for(const e of root.querySelectorAll('[data-u]')){const m=await C?.user(e.dataset.u);if(m){const a=tot(m);e.textContent=t('فاز {0} من {1}',a.w,a.g)+(a.g?` (${pct(a)})`:'')}}};
const pplHTML=(L,x)=>`<ul class="ppl">${L.map((p,i)=>`<li>${faceP(p,idleOf(p))}<em>${esc(p.name)}${bdP(p)}${p.u?`<small data-u="${esc(p.u)}"></small>`:''}</em>${x(p,i)}</li>`).join('')}</ul>`;
function hostLobby(){const g=G;if(g?.mode!=='host'||g.s)return;const kk=JSON.stringify([g.seats.map(x=>[x.name,x.av,x.bot,x.u]),opt,!!g.room?.up,g.ch.length]);if(shKey==='host'&&g.lk===kk)return;g.lk=kk;const web=/^https?:/.test(location.protocol),link=web?location.href.split('#')[0]+'#'+g.code:'',N=g.seats.length,y=$('#sh').scrollTop,was=shKey;
 g.pub?.();const txt=t('تعال نلعب قطيفي ديل! رمز الغرفة: {0}',g.code)+(link?'\n'+link:''),B=(v,s)=>`<button data-k="pub" data-v="${v}" aria-pressed="${opt.pub===v}">${s}</button>`;
 const dr=$('#sh #ci')?.value||'',fc=document.activeElement?.id==='ci';
 sheet(`<h2>${t('غرفتك جاهزة')}</h2><div class="code">${g.code}</div><p>${g.room?.up?t('أرسل الرمز لأصحابك، وخل هالصفحة مفتوحة.'):t('جاري الاتصال…')}</p><div class="duo"><button class="btn o" id="cp">${t('انسخ الدعوة')}</button><a class="btn o" style="text-align:center;text-decoration:none" target="_blank" rel="noopener" href="https://wa.me/?text=${encodeURIComponent(txt)}">${t('واتساب')}</a></div>${pplHTML(g.seats,(x,i)=>`<span>${i?x.bot?t('كمبيوتر'):t('متصل'):t('صاحب الغرفة')}</span>${i?`<button class="ic" data-rm="${i}" aria-label="${t('شيل {0}',esc(x.name))}">${IC.x}</button>`:''}`)}<div class="duo"><button class="btn o" id="ab" ${N>5?'disabled':''}>${t('أضف كمبيوتر')}</button><button class="btn y" id="go" ${N<2?'disabled':''}>${t('ابدأ اللعب')}</button></div>${lobChat(g)}<div class="opts">${stagePick(opt.st)}<div class="seg"><span>${t('الغرفة')}</span><div>${B(1,t('عامة'))}${B(0,t('خاصة'))}</div></div><p class="hint">${opt.pub?t('تطلع في قائمة الغرف، وأي أحد يقدر يدخلها أو يتابعها.'):t('ما يدخلها إلا اللي عنده الرمز، وما أحد يتابعها.')}</p>${optHTML(N)}${lvPick()}</div><button class="btn o" id="cl">${t('سكّر الغرفة')}</button>`,'host',false);
 if(was==='host')$('#sh').scrollTop=y;wireOpt($('#sh'),()=>{g.seats.forEach(x=>{if(x.bot)x.bot=opt.lv});g.push();look();hostLobby()});uStat($('#sh'));wireChat($('#sh'),dr,fc);
 $('#cp').onclick=()=>navigator.clipboard?.writeText(txt).then(()=>toast(t('انتسخت الدعوة')),()=>toast(t('انسخ الرمز يدوياً')))??toast(t('انسخ الرمز يدوياً'));
 $('#ab').onclick=()=>{const i=shuf([...NPC.keys()]).find(i=>!g.seats.some(x=>x.av===i||x.name===nn(i)));g.seats.push(...bots([i],opt.lv));g.push();hostLobby()};
 document.querySelectorAll('#sh [data-rm]').forEach(b=>b.onclick=()=>{const x=g.seats[+b.dataset.rm];if(!x)return;if(x.cid){(g.out=g.out||new Set()).add(x.cid);g.room.send(x.cid,{k:'no',w:'صاحب الغرفة طلعك منها'})}g.seats.splice(+b.dataset.rm,1);g.push();hostLobby()});
 $('#go').onclick=()=>{g.s=E.create(g.seats,gameOpt(g.seats.length));g.s.gid=gid();play()};$('#cl').onclick=()=>{leave();ls.set('qd5-host',null);home()}}
function guestRoom(code,name,spec){let cid=ss.get('qd-cid');if(!cid){cid=rid();ss.set('qd-cid',cid)}if(spec)cid='w'+rid();wake();C?.where(spec?3:2);
 G={mode:spec?'spec':'guest',code,cid,last:0,t0:Date.now(),ch:[]};const g=G;let lob='';const hello=()=>spec?{k:'spec',c:cid,n:name,pk:g.room.pk}:{k:'join',c:cid,n:name,...meP(),f:myF(),pk:g.room.pk};
 const wait=(s,x='')=>{if(!g.v){sheet(`<h2>${t('غرفة {0}',esc(code))}</h2><p>${s}</p>${x}<button class="btn o" id="cl">${t('اطلع')}</button>`,'wait',false);$('#cl').onclick=()=>{leave();home()}}};wait(t('جاري الدخول…'));
 g.lob=()=>{const m=g.lm;if(!m||g.v)return;const dr=$('#sh #ci')?.value||'',fc=document.activeElement?.id==='ci',y=$('#sh').scrollTop;g.st=m.o.st||0;wait(t('بانتظار صاحب الغرفة يبدأ…'),pplHTML(m.p.map((n,i)=>({name:n,av:m.av?.[i],u:m.u?.[i]})),(_,i)=>`<span>${i===m.me?t('أنت'):m.b?.[i]?t('كمبيوتر'):''}</span>`)+`<p>${t('الفوز بـ{0} مجموعات',m.o.need)}${SEP()}${t('الطاولة')}: ${t(STG[m.o.st||0][1])}</p>${spec?'':lobChat(g)}`);$('#sh').scrollTop=y;uStat($('#sh'));if(!spec)wireChat($('#sh'),dr,fc);look()};
 g.room=new Room(code,cid,false,m=>{if(G!==g)return;g.last=Date.now();
  if(m.k==='no'){leave();home();if(m.s)return sheet(`<h2>${t('اللعبة بدأت')}</h2><p>${t('تقدر تتابعها مباشرة لين تخلص.')}</p><button class="btn y" id="wt">${t('تابع')}</button>`),$('#wt').onclick=()=>guestRoom(code,name,1);return toast(t(m.w))}if(m.k==='err')return toast(t(m.w));
  if(m.k==='chat')return chatIn(m);if(m.k==='chats'){g.ch=(m.L||[]).slice(-20);chatDraw();return g.lob()}
  if(m.k==='lob'){const k=JSON.stringify([m.p,m.o,m.u,m.b]);if(k!==lob||g.v){lob=k;g.v=null;g.lm=m;$('#game').hidden=true;g.lob()}return}
  if(m.k==='view'){if(g.q&&m.a===g.q.a)g.q=null;const old=g.v,v=m.v;if(spec){v.me=0;v.spec=1}if(old&&v.gid===old.gid&&v.ver<old.ver)return;g.v=v;if(!old||v.ver!==old.ver||v.gid!==old.gid)play();else{eye()}netbar()}},up=>{if(G===g&&up)g.room.send('h',hello());netbar()});
 g.hb=setInterval(()=>{if(G!==g)return;g.room.send('h',g.q?{k:'act',c:cid,...g.q}:spec||!g.last||Date.now()-g.last>9000?hello():{k:'hb',c:cid});if(!g.last&&Date.now()-g.t0>15000)wait(t('ما لقيت الغرفة لين الحين. تأكد من الرمز، وإن صاحب الغرفة فاتح صفحته.'));netbar()},2500);chatIcon()}
function netbar(){const g=G,e=$('#net');if(!g?.room)return e.hidden=true;const bad=!g.room.up||(g.mode!=='host'&&g.last&&Date.now()-g.last>13000);e.hidden=!bad;e.textContent=g.room.up?t('صاحب الغرفة غير متصل، ننتظره…'):t('انقطع النت، نحاول نرجع…')}
function eye(){const n=G?.mode==='host'?G.sp.size:G?.v?.w||0,e=$('#eye');e.hidden=!n;e.innerHTML=IC.eye+n;e.title=t('يتابعون: {0}',n)}

/* ---------- الشات ---------- */
const QK=['هههههه','يلا بسرعة','كفو!','حرام عليك!','شفت شلون؟','مبروك'];let unread=0;const bubs={};
const lines=g=>g.ch.map(m=>`<p class="${m.n===myName(g)?'me':''}"><b>${esc(m.n)}</b>${esc(m.x)}</p>`).join('')||`<p class="none">${t('ما فيه رسايل. ابدأ أنت.')}</p>`;
const myName=g=>g.mode==='host'?g.seats[0].name:g.v?g.v.P[g.v.me].name:g.lm?.p[g.lm.me];
const chatBox=g=>`<div class="cl">${lines(g)}</div><div class="qk">${QK.map(q=>`<button data-q="${q}">${t(q)}</button>`).join('')}</div><form class="cf"><input id="ci" maxlength="120" autocomplete="off" enterkeyhint="send" placeholder="${t('اكتب رسالة…')}" aria-label="${t('اكتب رسالة…')}"><button class="ic" aria-label="${t('أرسل')}">${IC.send}</button></form>`;
const lobChat=g=>g.seats&&g.seats.filter(x=>!x.bot).length<2&&!g.ch.length||opt.mute?'':`<div class="lc"><h3>${t('الشات')}</h3>${chatBox(g)}</div>`;
function wireChat(root,draft='',foc){const f=root.querySelector('.cf');if(!f)return;const i=f.querySelector('input');i.value=draft;if(foc)i.focus();const c=root.querySelector('.cl');c.scrollTop=1e6;f.onsubmit=e=>{e.preventDefault();if(sayChat(i.value))i.value=''};root.querySelectorAll('[data-q]').forEach(b=>b.onclick=()=>sayChat(t(b.dataset.q)))}
let lastSent=0;function sayChat(x){x=String(x).trim();const w=Date.now();if(!x||!G?.room)return false;if(w-lastSent<800){toast(t('لحظة…'));return false}lastSent=w;if(G.mode==='host')G.say(0,x);else G.room.send('h',{k:'chat',c:G.cid,x});return true}
function chatIn(m){const g=G;if(!g)return;if(g.mode!=='host')g.ch=g.ch.concat(m).slice(-40);if(opt.mute)return;if(g.v){bubs[m.f]={x:m.x,t:Date.now()};if($('#chat').hidden){unread++;chatIcon()}else chatDraw();draw();setTimeout(()=>{if(G===g&&g.v)draw()},4700)}else g.mode==='host'?hostLobby():g.lob?.()}
function chatIcon(){const b=$('#t-chat');b.hidden=!G?.room||G.mode==='spec'||!!opt.mute;const i=b.querySelector('i');i.hidden=!unread;i.textContent=unread>9?'9+':unread}
function chatDraw(){const e=$('#chat');if(e.hidden||!G?.room)return;const i=$('#chat #ci'),d=i?.value||'',f=document.activeElement===i;e.innerHTML=`<header><b>${t('الشات')}</b><button class="ic" id="cx" aria-label="${t('سكّر')}">${IC.x}</button></header>${chatBox(G)}`;wireChat(e,d,f);$('#cx').onclick=()=>{e.hidden=true}}
$('#t-chat').onclick=()=>{const e=$('#chat');e.hidden=!e.hidden;unread=0;chatIcon();chatDraw();if(!e.hidden&&innerWidth>=760)$('#chat #ci').focus()};

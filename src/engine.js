/* قطيفي ديل: محرك القوانين (مشترك بين اللعب ضد الكمبيوتر والأونلاين) */
const CARDS=(()=>{const L=[],add=(q,o)=>{while(q--)L.push({id:L.length,...o})};
 LANDS.forEach(([v,gs],i)=>add(1,{k:'land',v,gs,li:i}));
 add(NAMES._joker.q,{k:'joker',v:0,gs:GK});
 for(const[k,v,q,gs]of REST)k==='money'?add(q,{k,v}):add(q,{k,v,gs});
 add(NAMES._rentany.q,{k:'rentany',v:NAMES._rentany.v,gs:GK});
 for(const a in NAMES)if(a[0]!=='_')add(NAMES[a].q,{k:'act',a,v:NAMES[a].v,ty:NAMES[a].t});
 return L})();
/* أسماء البطاقات حسب اللغة */
function cardNames(){const en=LANG==='en'&&PACK==='orig';for(const c of CARDS){if(c.k==='land'){c.ns=en?ENL[c.li]:ARN.l[c.li];c.n=c.ns.join(' / ')}else c.n=c.k==='money'?M(c.v):c.k==='rent'?t('إيجار')+' '+c.gs.map(g=>GROUPS[g].n).join(' / '):NAMES[c.k==='act'?c.a:'_'+c.k].n}}
const HANDMAX=7,BLD={b_fun:5,b_fort:5,b_mall:3,b_sea:3};
const SELF=['again','draw2','vip','party','shield'],MONEY=['rent','rentany','debt','eid','zakat'];
const REACT=['change','cheque','rev','iron','no','norent','only','silent','awake','pass','stop','hold','dbl'];
const MAGIC=['rentany',...Object.keys(NAMES).filter(k=>k[0]!=='_'&&!['magic','set','iron','copy','dbl','silent',...REACT].includes(k))];
const PASSABLE=[...MONEY,'burn','sleep','one','nodraw','grab','peek','trade','take','seize','steal2'];
const hn=p=>Array.isArray(p.hand)?p.hand.length:p.hand;
const keyName=k=>k==='rent'?t('إيجار'):k==='rentany'?NAMES._rentany.n:NAMES[k].n;
cardNames();
const E={
 shuffle(a){for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a},
 create(players,opt){const s={ver:1,pid:0,opt:{need:3,lim:0,time:8,...opt},deck:E.shuffle(CARDS.map(c=>c.id)),disc:[],auc:[],cur:0,plays:0,vip:0,pend:null,win:null,turn:0,last:null,peek:null,log:[],
   P:players.map(p=>({name:p.name,u:p.u||null,bot:p.bot||0,f:p.f||0,av:p.av||0,hand:[],bank:[],L:{},B:{},K:{},shield:0,shc:null,sleep:0,one:0,nodraw:0}))};
  for(const p of s.P)p.hand=s.deck.splice(0,5);s.cur=Math.floor(Math.random()*s.P.length);E.begin(s);E.settle(s);return s},
 say(s,k,a,c,w,b){if(s.mute)return;s.log.push({i:(s.log.at(-1)?.i||0)+1,k,a,c:c??null,w:w??null,b:b||null});if(s.log.length>80)s.log.shift()},
 draw(s,p,n){let k=0;while(n--){if(!s.deck.length){if(!s.disc.length)break;s.deck=E.shuffle(s.disc);s.disc=[]}p.hand.push(s.deck.pop());k++}return k},
 /* ---- بداية الدور ---- */
 over(s){const p=s.P[s.cur],n=p.hand.length-HANDMAX;if(s.opt.lim&&n>0){for(let i=0;i<n;i++)E.toss(s,p,p.hand[Math.floor(Math.random()*p.hand.length)]);E.say(s,'drop',{p:s.cur,n})}E.next(s)},
 next(s){s.cur=(s.cur+1)%s.P.length;E.begin(s)},
 begin(s){const p=s.P[s.cur];s.turn++;s.vip=0;if(s.peek?.by===s.cur)s.peek=null;s.plays=3;
  if(p.shield&&!--p.shield){s.disc.push(p.shc);p.shc=null;E.say(s,'unshield',{p:s.cur})}
  for(const u of s.auc)if(u.by===s.cur)u.left--;E.aucs(s)},
 bestBid(s,u){return u.bids.filter(b=>E.sum(s.P[b.pid].bank)>=b.amt).sort((a,b)=>b.amt-a.amt)[0]},
 aucs(s){const u=s.auc.find(u=>u.by===s.cur&&u.left<=0);if(!u)return E.wake(s);const b=E.bestBid(s,u);
  if(!b){E.say(s,'aucNo',{c:u.c,p:u.by},u.c);E.aucEnd(s,u,null);return E.aucs(s)}
  s.pend={id:++s.pid,key:'auc',from:s.cur,u:u.id,bid:b,T:[{pid:s.cur,st:'auc',chain:[],pass:[]}]}},
 aucEnd(s,u,b){s.auc.splice(s.auc.indexOf(u),1);if(!b)return E.gain(s,s.P[u.by],u.c);
  const w=s.P[b.pid],o=s.P[u.by],pay=E.pickPay(w.bank,b.amt);pay.forEach(c=>{E.pull(w,c);o.bank.push(c)});E.gain(s,w,u.c);E.say(s,'aucWin',{p:b.pid,c:u.c,n:b.amt},u.c)},
 wake(s){const p=s.P[s.cur];if(!p.sleep)return E.start(s);p.sleep=p.one=p.nodraw=0;
  if(E.card(p,'awake')!=null)s.pend={id:++s.pid,key:'slept',from:s.cur,T:[{pid:s.cur,st:'wake',chain:[],pass:[]}]};
  else{E.say(s,'skip',{p:s.cur});E.next(s)}},
 start(s){const p=s.P[s.cur];if(p.one){p.one=0;s.plays=1;E.say(s,'one',{p:s.cur})}
  if(p.nodraw){p.nodraw=0;if(!p.hand.length){E.say(s,'nd0',{p:s.cur});return E.next(s)}E.say(s,'nd',{p:s.cur});return}
  if(p.hand.length)return E.say(s,'turn',{p:s.cur,n:E.draw(s,p,2)});
  if(s.P.some((q,i)=>i!==s.cur&&E.card(q,'hold')!=null))s.pend={id:++s.pid,key:'draw5',from:s.cur,T:[{pid:s.cur,st:'win',chain:[],pass:[]}]};
  else E.say(s,'turn5',{p:s.cur,n:E.draw(s,p,5)})},
 /* ---- استعلامات ---- */
 size:g=>GROUPS[g].r.length,cnt:(p,g)=>(p.L[g]||[]).length,
 full:(p,g)=>E.cnt(p,g)>=E.size(g)&&p.L[g].some(c=>CARDS[c].k==='land'),
 sets:p=>GK.filter(g=>E.full(p,g)).length,prot:(p,g)=>p.shield>0||p.K[g]!=null,
 rent(p,g){const n=Math.min(E.cnt(p,g),E.size(g));if(!n||!p.L[g].some(c=>CARDS[c].k==='land'))return 0;return GROUPS[g].r[n-1]+(E.full(p,g)?(p.B[g]||[]).reduce((t,b)=>t+b.v,0):0)},
 where:(p,c)=>GK.find(g=>(p.L[g]||[]).includes(c)),
 sum:a=>a.reduce((t,c)=>t+CARDS[c].v,0),
 steal:(p,any)=>GK.filter(g=>!E.prot(p,g)&&(any||!E.full(p,g))).flatMap(g=>p.L[g]||[]).filter(c=>CARDS[c].k==='land'),
 jokers:p=>GK.filter(g=>!E.prot(p,g)).flatMap(g=>p.L[g]||[]).filter(c=>CARDS[c].k==='joker'),
 card:(p,k)=>{const f=p.hand.find(c=>CARDS[c].a===k);return f!=null||k==='iron'||k==='set'||k==='dbl'||k==='silent'?f:p.hand.find(c=>CARDS[c].a==='magic')},
 payable:(p,x)=>[...p.bank,...(x.bank?[]:GK.filter(g=>!E.full(p,g)).flatMap(g=>p.L[g]||[]))].filter(c=>CARDS[c].v>0),
 worth(p,g){const n=E.cnt(p,g),z=E.size(g);return n>=z?-5:(n+1)/z*10+(n+1===z?10:0)+GROUPS[g].r[z-1]/10},
 home(p,c){const gs=CARDS[c].k==='joker'?GK.filter(g=>E.rent(p,g)):CARDS[c].gs;return gs.slice().sort((a,b)=>E.worth(p,b)-E.worth(p,a))[0]},
 pickPay(cards,amt){const L=cards.filter(c=>CARDS[c].v>0);if(E.sum(L)<=amt)return L;const best=new Map([[0,[]]]);for(const c of L)for(const[k,v]of[...best]){const n=k+CARDS[c].v;if(!best.has(n)||best.get(n).length>v.length+1)best.set(n,[...v,c])}
  return best.get(Math.min(...[...best.keys()].filter(k=>k>=amt)))},
 exact(cards,amt){const best=new Map([[0,[]]]);for(const c of cards)if(CARDS[c].v)for(const[k,v]of[...best]){const n=k+CARDS[c].v;if(n<=amt&&!best.has(n))best.set(n,[...v,c])}return best.get(amt)},
 poorest(s){return s.P.map((p,i)=>[E.sum(p.bank),Object.values(p.L).flat().length,(i-s.cur+s.P.length)%s.P.length,i]).sort((a,b)=>a[0]-b[0]||a[1]-b[1]||b[2]-a[2])[0][3]},
 /* ---- نقل البطاقات ---- */
 pull(p,c){const i=p.bank.indexOf(c);if(i>=0){p.bank.splice(i,1);return}const g=E.where(p,c);p.L[g].splice(p.L[g].indexOf(c),1);if(!p.L[g].length)delete p.L[g];E.fix(p,g)},
 fix(p,g){if(E.full(p,g))return;for(const b of p.B[g]||[])p.bank.push(b.c);delete p.B[g];if(p.K[g]!=null){p.bank.push(p.K[g]);delete p.K[g]}},
 put(p,c,g){(p.L[g]=p.L[g]||[]).push(c)},
 gain(s,p,c){const k=CARDS[c].k;if(k==='land')return E.put(p,c,E.home(p,c));if(k==='joker'){const g=E.home(p,c);return g?E.put(p,c,g):p.hand.push(c)}p.bank.push(c)},
 undisc(s,c){const i=s.disc.lastIndexOf(c);if(i>=0)s.disc.splice(i,1)},
 toss(s,p,c){p.hand.splice(p.hand.indexOf(c),1);s.disc.push(c)},
 /* ---- هل تنفع البطاقة الحين؟ يرجع السبب أو '' ---- */
 can(s,me,k,gs){const p=s.P[me],O=s.P.filter((_,i)=>i!==me),any=f=>O.some(f);
  if(k==='rent'||k==='rentany')return(gs||GK).some(g=>E.rent(p,g))?'':'ما عندك أراضي في مناطق هالبطاقة.';
  if(k in BLD)return E.sets(p)?'':'تحتاج مجموعة مكتملة عندك.';
  switch(k){
   case'burn':return any(q=>q.bank.length)?'':'بنوكهم كلها فاضية.';
   case'zakat':{const z=E.poorest(s);return s.P.some((q,i)=>i!==z&&E.sum(q.bank))?'':'ما أحد عنده فلوس في البنك.'}
   case'take':case'seize':case'half':return any(q=>E.steal(q).length)?'':'ما فيه أرض تقدر تاخذها الحين.';
   case'swap':return E.steal({...p,shield:0,K:{}}).length&&any(q=>E.steal(q).length)?'':'تحتاج أرض عندك وأرض عند غيرك، من مجموعات ناقصة.';
   case'buy':return any(q=>E.steal(q).some(c=>CARDS[c].v<=E.sum(p.bank)))?'':'ما فيه أرض تقدر تشتريها باللي في بنكك.';
   case'steal2':return any(q=>E.steal(q,1).length)?'':'ما فيه أرض مكشوفة.';
   case'set':return any(q=>GK.some(g=>E.full(q,g)&&!E.prot(q,g)))?'':'ما أحد عنده مجموعة مكتملة بدون حماية.';
   case'getj':return any(q=>E.jokers(q).length)?'':'ما فيه جوكر مكشوف.';
   case'grab':case'trade':case'peek':return any(q=>hn(q))?'':'أياديهم فاضية.';
   case'mix':return O.filter(q=>hn(q)).length>1?'':'تحتاج لاعبين غيرك في يدهم بطاقات.';
   case'pick':return s.disc.length?'':'كومة اللعب فاضية.';
   case'back':return p.bank.length?'':'بنكك فاضي.';
   case'lock':return GK.some(g=>E.full(p,g)&&p.K[g]==null)?'':'تحتاج مجموعة مكتملة عندك.';
   case'shield':return p.shield?'أراضيك محمية أصلاً.':'';
   case'auction':return E.steal({...p,shield:0},1).length?'':'ما عندك أرض تعرضها.';
   case'renew':return hn(p)>1?'':'ما في يدك غيرها.';
   case'copy':return!s.last?'ما فيه أمر قبلها.':s.plays<2?'تحتاج حركتين.':E.can(s,me,s.last.key,s.last.gs);
   case'magic':return MAGIC.some(m=>!E.can(s,me,m))?'':'ما تنفع الحين.'}
  return REACT.includes(k)?'هالبطاقة تنلعب وقت الرد بس':''},
 /* ---- الحركات ---- */
 act(s,me,a){const e=E._act(s,me,a);if(!e){E.settle(s);s.ver++}return e},
 _act(s,me,a){if(s.win!=null)return'انتهت اللعبة';const p=s.P[me];if(!p||!a||typeof a!=='object')return'حركة غير صحيحة';
  if(a.t==='bid'){const u=s.auc.find(u=>u.id===a.u),n=a.amt,top=u&&Math.max(0,...u.bids.map(b=>b.amt));if(!u||u.by===me)return'ما تقدر تزايد هنا';if(s.pend)return'لحظة، فيه حركة شغالة';if(!Number.isInteger(n)||n<=top)return'لازم تزيد على أعلى سعر';if(n>E.sum(p.bank))return'بنكك ما يكفي';
   u.bids=u.bids.filter(b=>b.pid!==me).concat({pid:me,amt:n});E.say(s,'bid',{p:me,n,c:u.c},u.c,me,'='+n);return null}
  if(s.pend)return E.reply(s,me,a);
  if(me!==s.cur)return'مو دورك';
  if(a.t==='end'){E.over(s);return null}
  if(a.t==='move'){const g=E.where(p,a.c),c=CARDS[a.c];if(!g||!c||a.g===g||!GROUPS[a.g]||p.K[g]!=null)return'ما تقدر تنقلها';if(c.k==='joker'?!E.rent(p,a.g):!c.gs.includes(a.g))return'ما تنفع في هالمجموعة';if(s.plays<1)return'خلصت حركاتك';
   E.pull(p,a.c);E.put(p,a.c,a.g);s.plays--;E.say(s,'move',{p:me,c:a.c,g:a.g},a.c);return null}
  const c=CARDS[a.c];if(!c||!p.hand.includes(a.c))return'البطاقة مو في يدك';
  if(a.t==='bank'){if(c.k==='land')return'الأراضي ما تنحط في البنك';const free=s.vip&&c.k==='money';if(!free&&s.plays<1)return'خلصت حركاتك';p.hand.splice(p.hand.indexOf(a.c),1);p.bank.push(a.c);if(!free)s.plays--;E.say(s,'bank',{p:me,n:c.v},a.c);return null}
  if(s.plays<1)return'خلصت حركاتك';
  if(a.t==='land'){if(c.k==='joker'?!GROUPS[a.g]||!E.rent(p,a.g):c.k!=='land'||!c.gs.includes(a.g))return'ما تنفع في هالمجموعة';p.hand.splice(p.hand.indexOf(a.c),1);E.put(p,a.c,a.g);s.plays--;E.say(s,'land',{p:me,c:a.c,g:a.g},a.c);return null}
  return a.t==='play'?E.play(s,me,a,c):'حركة غير معروفة'},
 play(s,me,a,c){const p=s.P[me];if(c.k!=='act'&&c.k!=='rent'&&c.k!=='rentany')return'ما تنلعب كذا';
  let k=c.k==='act'?c.a:c.k,gs=c.gs,cost=1;
  if(k==='copy'){if(!s.last)return'ما فيه أمر قبلها';k=s.last.key;gs=s.last.gs;cost=2}else if(k==='magic'){k=a.as;if(!MAGIC.includes(k))return'اختر وش تصير';gs=GK}
  if(REACT.includes(k))return'هالبطاقة تنلعب وقت الرد بس';const ex=[];
  if(a.x!=null){if(CARDS[a.x]?.a!=='dbl'||!p.hand.includes(a.x)||!k.startsWith('rent'))return'ما تنفع معها';ex.push(a.x)}
  if(a.sil!=null){if(CARDS[a.sil]?.a!=='silent'||!p.hand.includes(a.sil)||!MONEY.includes(k))return'ما تنفع معها';ex.push(a.sil)}
  cost+=ex.length;if(s.plays<cost)return`تحتاج ${cost} حركات`;const why=E.can(s,me,k,gs);if(why)return why;
  const T=s.P[a.to],ok=Number.isInteger(a.to)&&T&&a.to!==me,X=(pid,o)=>({pid,st:'win',chain:[],pass:[],...o}),oth=f=>s.P.map((_,i)=>i).filter(i=>i!==me&&(!f||f(s.P[i])));
  let list=null,d={},A={p:me,k,h:c.a==='copy'||c.a==='magic'?c.a:0,d:a.x!=null?1:0,s:a.sil!=null?1:0};const one=o=>{list=[X(a.to,o)];A.q=a.to};
  if(k==='rent'||k==='rentany'){if(!gs.includes(a.g)||!E.rent(p,a.g))return'اختر مجموعة عندك فيها أرض';const n=E.rent(p,a.g)*(a.x!=null?2:1);
   if(k==='rentany'){if(!ok)return'اختر لاعب';one({amt:n})}else list=oth().map(i=>X(i,{amt:n}));d.g=a.g;A.g=a.g;A.n=n}
  else if(k==='eid')list=oth().map(i=>X(i,{amt:2}));
  else if(k==='zakat'){const z=E.poorest(s);list=s.P.map((_,i)=>i).filter(i=>i!==z&&E.sum(s.P[i].bank)).map(i=>X(i,{amt:1,bank:1,to:z}));A.q=z;A.on=1}
  else if(k==='half')list=oth(q=>E.steal(q).length).map(i=>X(i));
  else if(['debt','burn','sleep','one','nodraw','peek','trade','grab'].includes(k)){if(!ok)return'اختر لاعب';if(k==='burn'&&!T.bank.length)return'بنكه فاضي';if(['peek','trade','grab'].includes(k)&&!T.hand.length)return'يده فاضية';
   if(k==='grab'){if(!Number.isInteger(a.i)||a.i<0||a.i>=T.hand.length)return'اختر بطاقة';d.i=a.i}one(k==='debt'?{amt:5}:{})}
  else if(['take','seize','swap','buy','steal2','getj'].includes(k)){const L=ok&&(k==='getj'?E.jokers(T):E.steal(T,k==='steal2'));if(!L||!L.includes(a.take))return'اختر أرض صحيحة';d.take=a.take;
   if(k==='swap'){if(!E.steal({...p,shield:0,K:{}}).includes(a.give))return'اختر أرض من عندك';d.give=a.give}if(k==='buy'&&E.sum(p.bank)<CARDS[a.take].v)return'بنكك ما يكفي';one({});A.c=a.take}
  else if(k==='set'){if(!ok||!GROUPS[a.g]||!E.full(T,a.g)||E.prot(T,a.g))return'اختر مجموعة مكتملة';d.g=a.g;one({});A.g=a.g;A.set=1}
  else if(k==='mix'){const U=s.P[a.to2];if(!ok||!U||a.to2===me||a.to2===a.to||!T.hand.length||!U.hand.length)return'اختر لاعبين';d.to2=a.to2;one({});A.u=a.to2}
  else if(k in BLD||k==='lock'){if(!GROUPS[a.g]||!E.full(p,a.g)||(k==='lock'&&p.K[a.g]!=null))return'اختر مجموعة مكتملة';A.g=a.g}
  else if(k==='pick'){if(!s.disc.includes(a.take))return'اختر بطاقة من الكومة'}
  else if(k==='back'){if(!p.bank.includes(a.take))return'اختر بطاقة من بنكك'}
  else if(k==='auction'){if(!E.steal({...p,shield:0},1).includes(a.take))return'اختر أرض من عندك';A.c=a.take}
  else if(SELF.includes(k))list=[X(me)];
  E.toss(s,p,a.c);ex.forEach(x=>E.toss(s,p,x));s.plays-=cost;s.last={key:k,gs};
  E.say(s,'play',A,a.c,me,k);
  if(list)s.pend={id:++s.pid,key:k,from:me,card:a.c,sil:a.sil!=null?1:0,...d,T:list};
  else if(k in BLD){E.undisc(s,a.c);(p.B[a.g]=p.B[a.g]||[]).push({c:a.c,v:BLD[k]})}
  else if(k==='lock'){E.undisc(s,a.c);p.K[a.g]=a.c}
  else if(k==='pick'){E.undisc(s,a.take);p.hand.push(a.take);E.say(s,'pick',{p:me,c:a.take},a.take)}
  else if(k==='back'){E.pull(p,a.take);p.hand.push(a.take)}
  else if(k==='renew'){const n=p.hand.length;s.deck.unshift(...p.hand);p.hand=[];E.draw(s,p,n)}
  else if(k==='auction'){E.pull(p,a.take);s.auc.push({id:++s.pid,c:a.take,by:me,left:2,bids:[]})}
  return null},
 /* ---- الردود ---- */
 passTo(s,x){const q=s.pend;if(!PASSABLE.includes(q.key)||s.P.length<3)return[];return s.P.map((_,i)=>i).filter(i=>{const t=s.P[i];if(i===x.pid||i===q.from||i===x.to)return false;
   if(MONEY.includes(q.key))return E.sum(t.bank)>=x.amt;if(q.key==='burn')return t.bank.length;if(['grab','peek','trade'].includes(q.key))return hn(t);if(q.key==='steal2')return E.steal(t,1).length;if(q.key==='take'||q.key==='seize')return E.steal(t).length;return true})},
 react(s,me,x){const q=s.pend,p=s.P[me],top=x.chain.at(-1),o=[],add=k=>{const c=E.card(p,k);if(c!=null)o.push({r:k,c})};
  if(x.st!=='win'||x.done||!Array.isArray(p.hand))return o;
  if(top){if(top.by!==me&&top.r!=='iron'){add('no');add('iron')}return o}
  if(me===q.from)return o;if(q.key==='draw5'){add('hold');return o}if(SELF.includes(q.key)||q.key==='slept'){add('stop');return o}
  if(!q.sil){if(me===x.pid){if(q.key.startsWith('rent'))add('norent');if(MONEY.includes(q.key)){add('rev');if(!x.bank&&E.sum(p.bank)<x.amt&&E.payable(p,x).length>p.bank.filter(c=>CARDS[c].v).length)add('only')}if(E.passTo(s,x).length)add('pass')}add('no')}
  add('iron');return o},
 open:(s,x)=>s.P.map((_,i)=>i).filter(i=>!x.pass.includes(i)&&E.react(s,i,x).length),
 reply(s,me,a){const q=s.pend,p=s.P[me];if(a.q!==q.id)return'حركة قديمة';
  if(a.t==='pass'){let n=0;q.T.forEach((x,i)=>{if(!x.done&&(x.st==='win'?(a.i==null||a.i===i)&&E.react(s,me,x).length&&!x.pass.includes(me):x.st==='wake'&&x.pid===me)){x.st==='wake'?(x.done=1,x.skip=1):x.pass.push(me);n++}});return n?null:'ما فيه شي ترد عليه'}
  const x=q.T[a.i];if(!x||x.done)return'خلصت هالحركة';
  if(a.t==='re'){if(x.st==='wake'){if(x.pid!==me||a.r!=='awake')return'ما تنفع';const c=E.card(p,'awake');E.toss(s,p,c);E.say(s,'re',{p:me,k:'awake'},c,me,'awake');x.st='win';return null}
   const o=E.react(s,me,x).find(o=>o.r===a.r);if(!o)return'ما تنفع هالبطاقة الحين';if(a.r==='pass'&&!E.passTo(s,x).includes(a.to2))return'اختر لاعب ثاني يقدر';
   E.toss(s,p,o.c);E.say(s,'re',{p:me,k:a.r,...(me!==x.pid&&!x.chain.length&&!SELF.includes(q.key)&&q.key!=='draw5'?{q:x.pid}:{}),...(a.r==='pass'?{u:a.to2}:{})},o.c,me,a.r);
   x.chain.push({by:me,r:a.r,...(a.r==='pass'?{to2:a.to2}:{})});x.pass=[];return null}
  if(x.pid!==me)return'انتظر دورك';
  if(a.t==='pay'&&x.st==='pay'){if(a.use==='cheque'){const c=E.card(p,'cheque');if(c==null)return'ما عندك';E.toss(s,p,c);x.done=1;E.say(s,'cheque',{p:me},c,me,'cheque');return null}
   const as=E.payable(p,x),u=[...new Set(Array.isArray(a.cards)?a.cards:[])];if(!u.every(c=>as.includes(c)))return'بطاقة غير صحيحة';const n=E.sum(u);if(n<x.amt&&u.length<as.length)return'المبلغ ناقص';
   if(a.use==='change'){const c=E.card(p,'change');if(c==null||n<=x.amt)return'ما فيه باقي يرجع';E.toss(s,p,c);const r=s.P[x.to??q.from],back=E.exact([...r.bank,...u.filter(b=>p.bank.includes(b))],n-x.amt);
    if(!back){x.done=1;E.say(s,'chg0',{p:me,q:x.to??q.from},c,me,'change');return null}
    E.paid(s,x,u);back.forEach(b=>{E.pull(r,b);p.bank.push(b)});E.say(s,'chg',{p:me,q:x.to??q.from,n:n-x.amt},c,me,'change');return null}
   E.paid(s,x,u);return null}
  if(a.t==='give'&&x.st==='give'){if(!E.steal(p).includes(a.c))return'اختر أرض من مجموعة ناقصة';E.handOver(s,x,a.c);return null}
  if(a.t==='auc'&&x.st==='auc'){const u=s.auc.find(u=>u.id===q.u);if(!a.ok)E.say(s,'aucBack',{p:me,c:u.c},u.c);E.aucEnd(s,u,a.ok?q.bid:null);x.done=1;return null}
  return'رد غير صحيح'},
 handOver(s,x,c){const p=s.P[x.pid],r=s.P[s.pend.from];E.pull(p,c);E.gain(s,r,c);x.done=1;E.say(s,'gave',{p:x.pid,q:s.pend.from,c},c)},
 paid(s,x,cs){const p=s.P[x.pid],r=s.P[x.to??s.pend.from];cs.forEach(c=>E.pull(p,c));cs.forEach(c=>E.gain(s,r,c));x.done=1;E.say(s,cs.length?'paid':'broke',{p:x.pid,q:x.to??s.pend.from,n:E.sum(cs)},null,x.pid,cs.length?'-'+E.sum(cs):'broke')},
 /* مهلة الرد خلصت */
 expire(s,all){const q=s.pend;if(!q)return;for(const x of q.T)if(!x.done){if(x.st==='win')for(const i of E.open(s,x))if(all||(i!==x.pid&&i!==q.from))x.pass.push(i)}E.settle(s);s.ver++},
 close(s,x){const q=s.pend,f=s.P[q.from],t=s.P[x.pid],on=x.chain.length%2?x.chain[0]:null;
  if(q.key==='draw5'){x.done=1;E.say(s,on?'only2':'turn5',{p:x.pid,n:E.draw(s,t,on?2:5)});return}
  if(q.key==='slept'){x.done=1;x.skip=on?1:0;return}
  if(on){if(on.r==='rev'){x.to=x.pid;x.pid=q.from;x.bank=0;x.st='pay';return}if(on.r==='only'){x.bank=1;x.st='pay';return}
   if(on.r==='pass'){x.pid=on.to2;x.chain=[];x.pass=[];if(q.take!=null&&q.key!=='swap'){const L=E.steal(s.P[x.pid],q.key==='steal2');q.take=L.sort((a,b)=>AI.gain(f,b)-AI.gain(f,a))[0]}if(q.key==='grab')q.i=Math.floor(Math.random()*s.P[x.pid].hand.length);return}
   x.done=1;return}
  if(MONEY.includes(q.key)){x.st='pay';return}if(q.key==='half'){x.st='give';return}
  x.done=1;const nx=(k,o)=>E.say(s,k,{p:q.from,...o},q.card);
  switch(q.key){
   case'again':s.plays=3;s.vip=0;nx('again',{n:E.draw(s,f,2)});break;
   case'draw2':E.draw(s,f,2);break;case'vip':s.vip=1;break;case'party':s.plays+=3;break;
   case'shield':E.undisc(s,q.card);f.shield=2;f.shc=q.card;break;
   case'burn':s.disc.push(...t.bank);t.bank=[];nx('burned',{p:x.pid});break;
   case'sleep':t.sleep=1;break;case'one':t.one=1;break;case'nodraw':t.nodraw=1;break;
   case'peek':s.peek={by:q.from,of:x.pid,cards:t.hand.slice(),id:q.id};break;
   case'trade':[f.hand,t.hand]=[t.hand,f.hand];break;
   case'grab':if(t.hand.length)f.hand.push(t.hand.splice(Math.min(q.i,t.hand.length-1),1)[0]);break;
   case'mix':{const u=s.P[q.to2],grab=z=>{const o=[];for(let i=0;i<2&&z.hand.length;i++)o.push(z.hand.splice(Math.floor(Math.random()*z.hand.length),1)[0]);return o},A=grab(t),B=grab(u),all=E.shuffle([...A,...B]);t.hand.push(...all.splice(0,A.length));u.hand.push(...all);break}
   case'take':case'steal2':case'getj':if(E.where(t,q.take)){E.pull(t,q.take);E.gain(s,f,q.take);nx('took',{c:q.take})}break;
   case'seize':E.pull(t,q.take);s.deck.splice(Math.floor(Math.random()*(s.deck.length+1)),0,q.take);break;
   case'swap':E.pull(t,q.take);E.pull(f,q.give);E.gain(s,f,q.take);E.gain(s,t,q.give);break;
   case'buy':{const pay=E.pickPay(f.bank,CARDS[q.take].v);pay.forEach(c=>{E.pull(f,c);t.bank.push(c)});E.pull(t,q.take);E.gain(s,f,q.take);nx('bought',{c:q.take,n:E.sum(pay)});break}
   case'set':{const g=q.g;f.L[g]=[...(f.L[g]||[]),...t.L[g]];if(t.B[g])f.B[g]=[...(f.B[g]||[]),...t.B[g]];delete t.L[g];delete t.B[g];nx('tookset',{g});break}}},
 settle(s){for(let guard=0;guard<200;guard++){
   for(let i=0;!s.pend&&i<s.P.length;i++){const k=(s.cur+i)%s.P.length;if(E.sets(s.P[k])>=s.opt.need){s.win=k;E.say(s,'win',{p:k,n:s.opt.need});return}}
   const q=s.pend;if(!q){const p=s.P[s.cur];if(s.plays<1&&!(s.vip&&p.hand.some(c=>CARDS[c].k==='money'))){E.over(s);continue}return}let ch=0;
   for(const x of q.T){if(x.done)continue;const p=s.P[x.pid];
    if(x.st==='win'&&!E.open(s,x).length){E.close(s,x);ch=1}
    else if(x.st==='pay'){const as=E.payable(p,x);if(!as.length||(E.sum(as)<=x.amt&&E.card(p,'cheque')==null)){E.paid(s,x,as);ch=1}}
    else if(x.st==='give'){const L=E.steal(p);if(!L.length){x.done=1;ch=1}else if(L.length===1){E.handOver(s,x,L[0]);ch=1}}}
   if(q.T.every(x=>x.done)){s.pend=null;ch=1;if(q.key==='auc')E.aucs(s);if(q.key==='slept'){if(q.T[0].skip){E.say(s,'skip',{p:s.cur});E.next(s)}else E.start(s)}}
   if(!ch)return}throw Error('settle')},
 waiting(s){if(s.win!=null)return[];const q=s.pend;if(!q)return[s.cur];return[...new Set(q.T.filter(x=>!x.done).flatMap(x=>x.st==='win'?E.open(s,x):[x.pid]))]},
 view(s,me){return{...s,me,deck:s.deck.length,peek:s.peek?.by===me?s.peek:null,P:s.P.map((p,i)=>({...p,hand:i===me||s.win!=null?p.hand:p.hand.length}))}}
};
/* ---- اللاعب الآلي: 1 سهل جداً، 2 سهل، 3 عادي، 4 صعب، 5 محترف ---- */
const AI={
 gain:(q,c)=>CARDS[c].k==='joker'?18:Math.max(...CARDS[c].gs.map(g=>E.worth(q,g))),
 loss(s,p,c){const g=E.where(p,c);return g?(E.full(p,g)?30:E.cnt(p,g)/E.size(g)*12)+CARDS[c].v:0},
 wins(s){/* هل الأمر الحالي يخلي صاحبه يفوز؟ */const q=s.pend,f=s.P[q.from];if(E.sets(f)<s.opt.need-1)return false;if(q.key==='set')return!E.full(f,q.g);
  return['take','steal2','swap','buy'].includes(q.key)&&CARDS[q.take].gs.some(g=>E.cnt(f,g)===E.size(g)-1)},
 hurt(s,x){const q=s.pend,t=s.P[x.pid],f=s.P[q.from];if(MONEY.includes(q.key))return Math.min(x.amt,E.sum(E.payable(t,x)))*2.2;
  return{set:45,take:AI.loss(s,t,q.take)+4,steal2:AI.loss(s,t,q.take)+5,getj:18,swap:AI.loss(s,t,q.take)-3,buy:AI.loss(s,t,q.take)-4,seize:AI.loss(s,t,q.take),burn:E.sum(t.bank)*1.4,sleep:11,nodraw:7,one:6,half:6,trade:(t.hand.length-f.hand.length)*3,grab:4,peek:1,mix:3}[q.key]||0},
 reply(s,me,lv){const q=s.pend,p=s.P[me],b={q:q.id},R=[0,.12,.5,1,1,1][lv];
  for(let i=0;i<q.T.length;i++){const x=q.T[i];if(x.done)continue;b.i=i;
   if(x.st==='wake'&&x.pid===me)return{t:'re',r:'awake',...b};
   if(x.st==='auc'&&x.pid===me)return{t:'auc',ok:q.bid.amt>=CARDS[s.auc.find(u=>u.id===q.u).c].v||AI.gain(p,s.auc.find(u=>u.id===q.u).c)<4,...b};
   if(x.st==='give'&&x.pid===me)return{t:'give',c:E.steal(p).sort((a,c)=>AI.loss(s,p,a)-AI.loss(s,p,c))[0],...b};
   if(x.st==='pay'&&x.pid===me){const real=k=>p.hand.some(c=>CARDS[c].a===k);if(real('cheque')&&(x.amt>=4||E.sum(p.bank)<x.amt))return{t:'pay',use:'cheque',cards:[],...b};const cards=AI.pay(s,p,x);return{t:'pay',cards,...(real('change')&&E.sum(cards)-x.amt>=2?{use:'change'}:{}),...b}}
   if(x.st==='win'&&!x.pass.includes(me)){const o=E.react(s,me,x);if(!o.length)continue;const has=k=>{const f=o.find(o=>o.r===k);return f&&(CARDS[f.c].a!=='magic'||AI.wins(s)||q.key==='set')},re=(r,e)=>({t:'re',r,...b,...e});
    if(Math.random()>R)return{t:'pass',...b};const top=x.chain.at(-1);
    if(top){const h=AI.hurt(s,x),mine=(me===x.pid&&x.chain.length%2===0)||(me===q.from&&x.chain.length%2===1);if(mine&&h>=16||me!==q.from&&me!==x.pid&&x.chain.length%2===0&&AI.wins(s)){if(has('no'))return re('no');if(has('iron')&&h>=24)return re('iron')}return{t:'pass',...b}}
    if(q.key==='draw5')return has('hold')?re('hold'):{t:'pass',...b};
    if(has('stop'))return E.sets(s.P[q.from])>=s.opt.need-1||Math.random()<.4?re('stop'):{t:'pass',...b};
    if(me!==x.pid){if(AI.wins(s)){if(has('no'))return re('no');if(has('iron'))return re('iron')}return{t:'pass',...b}}
    const h=AI.hurt(s,x)+(AI.wins(s)?40:0);
    if(has('rev')&&x.amt>=4)return re('rev');if(has('norent')&&x.amt>=3)return re('norent');if(has('only')&&h>=6)return re('only');
    if(has('pass')&&h>=9){const L=E.passTo(s,x);return re('pass',{to2:L.sort((a,b)=>E.sets(s.P[b])-E.sets(s.P[a]))[0]})}
    if(has('no')&&h>=14)return re('no');if(has('iron')&&h>=26)return re('iron');return{t:'pass',...b}}}
  return{t:'pass',q:q.id}},
 pay(s,p,x){const as=E.payable(p,x);if(E.sum(as)<=x.amt)return as;const bank=p.bank.filter(c=>CARDS[c].v>0);if(E.sum(bank)>=x.amt)return E.pickPay(bank,x.amt);
  const out=[...bank];for(const c of as.filter(c=>!bank.includes(c)).sort((a,b)=>AI.loss(s,p,a)-AI.loss(s,p,b))){if(E.sum(out)>=x.amt)break;out.push(c)}
  for(const c of[...out].reverse())if(E.sum(out)-CARDS[c].v>=x.amt)out.splice(out.indexOf(c),1);return out},
 move(s,me,lv=3){return lv>3?AI.think(s,me,lv):AI.quick(s,me,lv)},
 quick(s,me,lv=3){if(s.pend)return AI.reply(s,me,lv);const L=AI.options(s,me,lv);return L&&L[0][1]},
 options(s,me,lv=3){if(s.cur!==me)return null;const p=s.P[me],O=s.P.map((_,i)=>i).filter(i=>i!==me),H=p.hand.map(c=>CARDS[c]);
  for(const u of s.auc){if(u.by===me)continue;const top=u.bids.slice().sort((a,b)=>b.amt-a.amt)[0],v=CARDS[u.c].v,n=Math.max((top?.amt||0)+1,Math.min(v,2));if(top?.pid!==me&&AI.gain(p,u.c)>9&&n<=v+3&&n<=E.sum(p.bank))return[[99,{t:'bid',u:u.id,amt:n}]]}
  const end={t:'end'},money=H.filter(c=>c.k==='money');if(s.vip&&money.length)return[[99,{t:'bank',c:money[0].id}]];if(!s.plays)return[[0,end]];if(lv<3&&s.plays<3&&Math.random()<[0,.4,.12][lv])return[[0,end]];
  if(lv>2)for(const g of GK)for(const c of p.L[g]||[])if(CARDS[c].gs.length>1&&p.K[g]==null&&(!E.full(p,g)||E.cnt(p,g)>E.size(g)))for(const h of CARDS[c].k==='joker'?GK.filter(h=>E.rent(p,h)):CARDS[c].gs)if(h!==g&&E.cnt(p,h)===E.size(h)-1)return[[99,{t:'move',c,g:h}]];
  const th=i=>E.sets(s.P[i])*20+E.sum(s.P[i].bank)+Object.keys(s.P[i].L).length*2,by=(f,L=O)=>L.slice().sort((a,b)=>f(b)-f(a)),opts=[],add=(w,a)=>opts.push([w+Math.random()*[0,60,22,1.5,1,.5][lv],a]);
  const real=k=>p.hand.find(c=>CARDS[c].a===k);
  const plan=(k,c,as,gs,f=0)=>{const go=(w,o)=>add(w-f,{t:'play',c,...(as?{as}:{}),...o});if(E.can(s,me,k,gs))return;
   if(k==='rent'||k==='rentany'){const g=(gs||GK).slice().sort((a,b)=>E.rent(p,b)-E.rent(p,a))[0],n=E.rent(p,g),R=O.filter(i=>E.payable(s.P[i],{}).length);if(!n||!R.length)return;const cb=CARDS[c].a==='copy'?2:1,x=n>=3&&s.plays>cb?real('dbl'):null,sil=n*(x!=null?2:1)>=6&&s.plays>cb+(x!=null?1:0)?real('silent'):null;
    return go(11+n*3*(k==='rent'?Math.sqrt(R.length):1),{g,...(k==='rentany'?{to:by(th,R)[0]}:{}),...(x!=null?{x}:{}),...(sil!=null?{sil}:{})})}
   if(k in BLD||k==='lock'){const g=GK.filter(g=>E.full(p,g)&&(k!=='lock'||p.K[g]==null)).sort((a,b)=>E.rent(p,b)-E.rent(p,a))[0];return go(k==='lock'?33:17,{g})}
   const lands=(any,val)=>{let b=null;for(const i of O)for(const t of k==='getj'?E.jokers(s.P[i]):E.steal(s.P[i],any)){const w=val(i,t);if(!b||w>b.w)b={w,to:i,take:t}}return b};
   switch(k){
    case'debt':{const R=O.filter(i=>E.payable(s.P[i],{}).length);if(R.length)go(25,{to:by(th,R)[0]});break}
    case'eid':if(O.some(i=>E.payable(s.P[i],{}).length))go(19+O.length*2,{});break;
    case'zakat':go(E.poorest(s)===me?22:3,{});break;
    case'again':if(s.plays===1||p.hand.length<3)go(36,{});break;case'party':if(p.hand.length>4&&s.plays===1)go(38,{});break;case'vip':if(money.length>1)go(37,{});break;case'draw2':go(35,{});break;
    case'burn':{const i=by(i=>E.sum(s.P[i].bank))[0],n=E.sum(s.P[i].bank);if(n>=5)go(14+n*1.5,{to:i});break}
    case'sleep':case'one':case'nodraw':{const i=by(th)[0];if(!s.P[i].sleep)go(k==='sleep'?24:15,{to:i});break}
    case'peek':go(2,{to:by(th,O.filter(i=>s.P[i].hand.length))[0]});break;case'grab':{const i=by(i=>s.P[i].hand.length)[0];go(20,{to:i,i:Math.floor(Math.random()*s.P[i].hand.length)});break}
    case'trade':{const i=by(i=>s.P[i].hand.length)[0];if(s.P[i].hand.length>p.hand.length+1)go(22,{to:i});break}
    case'mix':{const L=by(i=>s.P[i].hand.length);go(4,{to:L[0],to2:L[1]});break}
    case'take':{const b=lands(0,(i,t)=>AI.gain(p,t)+E.worth(s.P[i],E.where(s.P[i],t))/3);if(b&&b.w>6)go(18+b.w,{to:b.to,take:b.take});break}
    case'steal2':{const b=lands(1,(i,t)=>AI.gain(p,t)+(E.full(s.P[i],E.where(s.P[i],t))?14:0));if(b&&b.w>9)go(19+b.w,{to:b.to,take:b.take});break}
    case'getj':{const b=lands(0,(i,t)=>E.full(s.P[i],E.where(s.P[i],t))?20:10);if(b)go(22+b.w,{to:b.to,take:b.take});break}
    case'seize':{const b=lands(0,(i,t)=>AI.loss(s,s.P[i],t));if(b&&b.w>7)go(10+b.w,{to:b.to,take:b.take});break}
    case'buy':{const b=lands(0,(i,t)=>CARDS[t].v<=E.sum(p.bank)?AI.gain(p,t):-99);if(b&&b.w>9)go(16+b.w,{to:b.to,take:b.take});break}
    case'swap':{const mine=E.steal({...p,shield:0,K:{}}).sort((a,b)=>AI.loss(s,p,a)-AI.loss(s,p,b))[0],b=lands(0,(i,t)=>AI.gain(p,t)-AI.loss(s,p,mine)/2-(AI.gain(s.P[i],mine)>12?8:0));if(b&&b.w>6)go(14+b.w,{to:b.to,take:b.take,give:mine});break}
    case'set':{let b=null;for(const i of O)for(const g of GK)if(E.full(s.P[i],g)&&!E.prot(s.P[i],g)){const w=GROUPS[g].r.at(-1)+(E.full(p,g)?-20:0)+E.sets(s.P[i])*5;if(!b||w>b.w)b={w,to:i,g}}if(b&&b.w>0)go(75,{to:b.to,g:b.g});break}
    case'half':go(30+O.length,{});break;case'shield':if(E.sets(p))go(28,{});else if(Object.keys(p.L).length>2)go(12,{});break;
    case'auction':{const L=E.steal({...p,shield:0}).sort((a,b)=>AI.loss(s,p,a)-AI.loss(s,p,b))[0];if(L!=null&&Object.values(p.L).flat().length>6)go(5,{take:L});break}
    case'pick':{const v=c=>{const d=CARDS[c];return d.k==='joker'?30:d.k==='land'?AI.gain(p,c)+8:d.a==='set'?28:d.a==='iron'?26:d.a==='no'?22:d.k==='money'?d.v*2:8},t=s.disc.slice().sort((a,b)=>v(b)-v(a))[0];if(v(t)>14)go(12+v(t),{take:t});break}
    case'back':{const t=p.bank.find(c=>['set','no','iron','take','steal2'].includes(CARDS[c].a));if(t!=null)go(16,{take:t});break}
    case'renew':if(p.hand.length>3&&!H.some(c=>c.k==='land'))go(9,{});break}};
  for(const c of H){
   if(c.k==='land'||c.k==='joker'){const g=E.home(p,c.id);if(g){const w=E.worth(p,g);if(w>0&&(c.k==='land'||E.cnt(p,g)===E.size(g)-1))add(30+w,{t:'land',c:c.id,g});else if(c.k==='land')add(6,{t:'land',c:c.id,g})}}
   else if(c.k==='money')add(8+c.v+(E.sum(p.bank)<6?14:0),{t:'bank',c:c.id});
   else if(c.k==='rent'||c.k==='rentany')plan(c.k,c.id,null,c.gs);
   else if(c.a==='copy'){if(s.last&&s.plays>1)plan(s.last.key,c.id,null,s.last.gs,8)}
   else if(c.a==='magic'){for(const m of['getj','steal2','take','half','again'])plan(m,c.id,m,GK,14)}
   else if(!REACT.includes(c.a))plan(c.a,c.id);
   if(c.v&&(c.k==='rent'||c.k==='rentany'||c.k==='act')&&(E.sum(p.bank)<3||p.hand.length>7)&&!['iron','no','set','magic'].includes(c.a))add(p.hand.length>7?7:5,{t:'bank',c:c.id})}
  opts.push([lv<3?3:.5,end]);return opts.sort((a,b)=>b[0]-a[0])},
 /* صعب ومحترف: يجرب كل خيار في نسخ خيالية من اللعبة (بدون ما يشوف أوراق غيره) ويختار الأفضل */
 guess(s,me){const d=JSON.parse(JSON.stringify({...s,log:[],mute:1})),known=d.peek?.by===me?d.peek.of:-1,pool=[...d.deck];d.P.forEach((p,i)=>{if(i!==me&&i!==known)pool.push(...p.hand)});E.shuffle(pool);d.P.forEach((p,i)=>{if(i!==me&&i!==known)p.hand=pool.splice(0,p.hand.length)});d.deck=pool;return d},
 power(s,p){const L=GK.map(g=>{const z=E.size(g),n=Math.min(E.cnt(p,g),z)/z;return n===1?1+(E.prot(p,g)?.12:0):n*n*.72}).sort((a,b)=>b-a).slice(0,s.opt.need+1);let t=0;L.forEach((v,i)=>t+=i<s.opt.need?v:v*.35);
  return t/s.opt.need+Math.min(E.sum(p.bank),25)*.005+Math.min(hn(p),9)*.012+p.hand.reduce((a,c)=>a+({iron:.05,no:.035,set:.05,magic:.04,steal2:.03,take:.02}[CARDS[c].a]||0),0)},
 play(s,me,stop){let k=0;while(s.win==null&&s.turn<stop&&k++<260){const w=E.waiting(s)[0];if(w==null)break;if(E.act(s,w,AI.quick(s,w,3))){if(s.pend)E.expire(s,1);else E.act(s,w,{t:'end'})}}
  if(s.win!=null)return s.win===me?1:0;const f=s.P.map(p=>Math.exp(AI.power(s,p)*7)),t=f.reduce((a,b)=>a+b);return f[me]/t},
 cands(s,me,lv){const q=s.pend;if(!q)return AI.options(s,me,3).slice(0,lv>4?7:4).map(o=>o[1]);const base=AI.reply(s,me,3);if(!['re','pass'].includes(base?.t))return[base];
  for(let i=0;i<q.T.length;i++){const x=q.T[i];if(x.done||x.st!=='win'||x.pass.includes(me))continue;const o=E.react(s,me,x);if(!o.length)continue;const b={q:q.id,i},L=[base,{t:'pass',...b}];
   for(const z of o)if(z.r==='pass')E.passTo(s,x).forEach(to2=>L.push({t:'re',r:'pass',to2,...b}));else L.push({t:'re',r:z.r,...b});const seen=new Set();return L.filter(a=>{const k=JSON.stringify(a);return!seen.has(k)&&seen.add(k)}).slice(0,7)}
  return[base]},
 think(s,me,lv){const L=AI.cands(s,me,lv);if(L.length<2)return L[0];const S=L.map(()=>0),n=s.P.length,depth=s.turn+n*(lv>4?3:1)+1,max=AI.runs||(lv>4?40:10),t0=Date.now(),lim=AI.runs?1e9:lv>4?420:140;let k=0;
  for(;k<max&&(k<3||Date.now()-t0<lim);k++){const base=JSON.stringify(AI.guess(s,me));L.forEach((a,i)=>{const d=JSON.parse(base);if(E.act(d,me,a)){S[i]-=1;return}S[i]+=AI.play(d,me,depth)})}
  let b=0;const edge=i=>S[i]/k+(i===0?.012:0);for(let i=1;i<L.length;i++)if(edge(i)>edge(b))b=i;return L[b]}
};
if(typeof module!=='undefined')module.exports={setLang,logText,t,LOGT,GROUPS,GK,NAMES,CARDS,E,AI,MAGIC,DESC};

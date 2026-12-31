/* المتصلين والغرف والحسابات (Firebase). إذا ما اشتغل، اللعبة تكمل عادي بدونه */
const Cloud=(()=>{const cfg={apiKey:'AIzaSyCRqxRXiX4r7ZMrRsLMIw_QOPL4tW5w2e4',authDomain:'qatifi-deal.firebaseapp.com',databaseURL:'https://qatifi-deal-default-rtdb.europe-west1.firebasedatabase.app',projectId:'qatifi-deal',appId:'1:606298215382:web:98eb448d373bd78c1b8a77'};
 const C={on:false,uid:null,name:null,me:null,rooms:[],online:0,up:false},F=window.FB,tab=rid(),L=[];let db,auth,where=0,room=null,offs=[],cache={},watch=false,idle;
 const ping=()=>L.forEach(f=>f()),fresh=()=>F.serverTimestamp();C.sub=f=>L.push(f);
 const mail=n=>[...new TextEncoder().encode(n.normalize('NFKC').toLowerCase())].map(b=>b.toString(16).padStart(2,'0')).join('')+'@p.qatifi-deal.web.app';
 const here=()=>F.ref(db,`online/${C.uid}/${tab}`),rref=()=>F.ref(db,'rooms/'+tab);
 const hi=()=>{if(!C.up||!C.uid)return;const r=here();F.onDisconnect(r).remove().catch(()=>{});F.set(r,{t:fresh(),r:where}).catch(()=>{});if(room){F.onDisconnect(rref()).remove().catch(()=>{});F.set(rref(),{...room,u:C.uid,t:fresh()}).catch(()=>{})}};
 const listen=()=>{offs.forEach(f=>f());offs=[];if(!C.uid||!watch){return}
  offs.push(F.onValue(F.ref(db,'online'),s=>{let n=0;const v=s.val()||{};for(const u in v)n+=Object.keys(v[u]).length;C.online=n;ping()},()=>{}),F.onValue(F.ref(db,'rooms'),s=>{const v=s.val()||{},now=Date.now();C.rooms=Object.entries(v).map(([id,r])=>({id,...r})).filter(r=>r&&typeof r.h==='string'&&now-(r.t||0)<240000).sort((a,b)=>b.p-a.p||b.t-a.t);C.live=true;ping()},()=>{}))};
 C.watch=w=>{if(w===watch)return;watch=w;if(C.on)listen()};
 C.where=w=>{if(w===where)return;where=w;if(C.on)hi()};
 let last='';C.room=r=>{const k=JSON.stringify(r);if(k===last)return;last=k;const had=room;room=r;if(!C.on||!C.uid)return;if(r)hi();else if(had){F.onDisconnect(rref()).cancel().catch(()=>{});F.remove(rref()).catch(()=>{})}};
 C.user=async u=>{if(!u||!C.on)return null;const c=cache[u];if(c&&Date.now()-c.t<45000)return c.v;try{const v=(await F.get(F.ref(db,'users/'+u))).val();cache[u]={t:Date.now(),v};return v}catch(e){return null}};
 const load=async()=>{C.me=null;C.name=null;const u=auth.currentUser;if(!u||u.isAnonymous)return;try{C.me=(await F.get(F.ref(db,'users/'+u.uid))).val();C.name=C.me?.n||null}catch(e){}};
 const why=e=>({'auth/email-already-in-use':'هالاسم مأخوذ. جرب اسم ثاني، أو ادخل بكلمة السر.','auth/invalid-credential':'الاسم أو كلمة السر غلط.','auth/user-not-found':'الاسم أو كلمة السر غلط.','auth/wrong-password':'الاسم أو كلمة السر غلط.','auth/weak-password':'كلمة السر 6 خانات أو أكثر.','auth/too-many-requests':'محاولات كثيرة. انتظر شوي وجرب.','auth/network-request-failed':'ما فيه نت.'}[e?.code]||'ما ضبط. جرب مرة ثانية.');
 C.join=async(n,p,av,neu)=>{if(!C.on)return'ما فيه اتصال بالحسابات الحين.';try{const old=C.uid;if(old&&C.up){F.remove(here()).catch(()=>{})}
   if(neu){const c=await F.createUserWithEmailAndPassword(auth,mail(n),p);await F.set(F.ref(db,'users/'+c.user.uid),{n,av,s:{g:0,w:0},o:{g:0,w:0},t:fresh()})}else await F.signInWithEmailAndPassword(auth,mail(n),p);
   C.uid=auth.currentUser.uid;await load();hi();listen();ping();return''}catch(e){hi();return why(e)}};
 C.out=async()=>{try{if(C.up)await F.remove(here());await F.signOut(auth)}catch(e){}};
 /* نتيجة لعبة: k = s ضد الكمبيوتر، o أونلاين */
 C.score=async(k,w)=>{if(!C.me||!C.on)return;const a=C.me[k]||{g:0,w:0},b={g:a.g+1,w:a.w+(w?1:0)};C.me={...C.me,[k]:b};delete cache[C.uid];ping();try{await F.update(F.ref(db,'users/'+C.uid),{[k]:b,t:fresh()})}catch(e){await load();ping()}};
 C.look=async s=>{if(!C.me)return'ما فيه اتصال بالحسابات الحين.';try{await F.update(F.ref(db,'users/'+C.uid),{lk:s});C.me={...C.me,lk:s};delete cache[C.uid];ping();return''}catch(e){return why(e)}};
 C.avatar=av=>{if(C.me&&C.me.av!==av){C.me.av=av;F.update(F.ref(db,'users/'+C.uid),{av}).catch(()=>{})}};
 C.start=()=>{if(!F||!/^https?:/.test(location.protocol)||window.QD_NOFB)return;try{const app=F.initializeApp(cfg);auth=F.initializeAuth(app,{persistence:F.persist});db=F.getDatabase(app);C.on=true;
   F.onAuthStateChanged(auth,async u=>{if(!u){C.uid=C.me=C.name=null;ping();F.signInAnonymously(auth).catch(()=>{});return}if(C.uid!==u.uid){C.uid=u.uid;await load();hi();listen();ping()}});
   F.onValue(F.ref(db,'.info/connected'),s=>{C.up=!!s.val();if(C.up)hi();ping()});setInterval(()=>{if(room)hi()},60000);
   document.addEventListener('visibilitychange',()=>{clearTimeout(idle);if(document.hidden)idle=setTimeout(()=>{if(!room)F.goOffline(db)},90000);else F.goOnline(db)})}catch(e){C.on=false}};
 return C})();

# الحسابات وقائمة الغرف ببديل وهمي لـFirebase داخل الصفحة
from playwright.sync_api import sync_playwright
STUB="""window.QD_FAST=99999;window.QD_BROKERS=['ws://127.0.0.1:9911'];
{const D={online:{a:{t:{t:1,r:0}},b:{x:{t:1,r:2},y:{t:1,r:0}}},rooms:{r1:{u:'a',h:'أبو حسين',av:4,c:'ABC34',n:3,p:1,st:2,w:2,t:Date.now()},r2:{u:'b',h:'زينب',av:5,c:'QWE77',n:2,p:0,st:1,w:0,t:Date.now()-5000},r3:{u:'c',h:'مجهول',av:8,c:'',n:4,p:1,st:4,w:0,t:Date.now()}},users:{}},L=[];
const get=p=>p.split('/').reduce((o,k)=>o?.[k],D)??null,put=(p,v)=>{const k=p.split('/'),l=k.pop();let o=D;for(const x of k)o=o[x]=o[x]||{};if(v==null)delete o[l];else o[l]=JSON.parse(JSON.stringify(v),(k,x)=>x==='@now'?Date.now():x);L.forEach(f=>f())};window.D=D;
const A={currentUser:null},subs=[];const go=u=>{A.currentUser=u;subs.forEach(f=>f(u))},acc={};
const S={initializeApp:()=>({}),initializeAuth:()=>A,persist:[],getDatabase:()=>({}),onAuthStateChanged:(a,f)=>{subs.push(f);setTimeout(()=>f(A.currentUser))},signInAnonymously:async()=>go({uid:'anon1',isAnonymous:true}),
createUserWithEmailAndPassword:async(a,m,p)=>{if(acc[m])throw{code:'auth/email-already-in-use'};acc[m]=p;go({uid:'U'+m.slice(0,6),email:m});return{user:A.currentUser}},signInWithEmailAndPassword:async(a,m,p)=>{if(acc[m]!==p)throw{code:'auth/invalid-credential'};go({uid:'U'+m.slice(0,6),email:m})},signOut:async()=>go(null),
ref:(d,p)=>p,onValue:(p,f)=>{const g=()=>f({val:()=>p==='.info/connected'?true:get(p)});if(p[0]!=='.')L.push(g);setTimeout(g);return()=>L.splice(L.indexOf(g),1)},onDisconnect:()=>({remove:async()=>{},cancel:async()=>{}}),set:async(p,v)=>put(p,v),get:async p=>({val:()=>get(p)}),remove:async p=>put(p,null),update:async(p,v)=>{for(const k in v)put(p+'/'+k,v[k])},serverTimestamp:()=>'@now',goOffline(){},goOnline(){}};
Object.defineProperty(window,'FB',{get:()=>S,set(){}})}"""
with sync_playwright() as p:
    b=p.chromium.launch();errs=[];g=b.new_context(viewport={'width':390,'height':844}).new_page();g.on('pageerror',lambda e:errs.append(str(e)));g.add_init_script(STUB);g.goto('http://127.0.0.1:8765/web.html');g.wait_for_timeout(1200)
    print('live',g.inner_text('#live').replace('\n',' '));g.screenshot(path='a0.png');g.click('#live');g.wait_for_timeout(300);g.screenshot(path='a1.png');g.click('#sh [data-x]')
    g.click('#acc');g.fill('#an','علي');g.fill('#ap','123');g.click('#ag1');print('short',g.inner_text('#toast'));g.fill('#ap','secret1');g.click('#ag1');g.wait_for_timeout(500);print('acc',g.inner_text('#sh h2'),g.evaluate("JSON.stringify(D.users)"));g.click('#sh [data-x]')
    # فوز في لعبة
    g.click('#solo');g.wait_for_timeout(200);g.evaluate("()=>{const s=QD.G.s;s.win=0;s.log.push({i:999,k:'win',a:{p:0,n:3}});s.ver++;QD.play()}");g.wait_for_timeout(400);print('score',g.evaluate("JSON.stringify(D.users)"));g.screenshot(path='a2.png');g.evaluate("QD.play()");g.click('#hm');g.wait_for_timeout(200)
    print('once',g.evaluate("Object.values(D.users)[0].s.g"));g.click('#acc');g.wait_for_timeout(200);g.screenshot(path='a3.png');g.click('#so');g.wait_for_timeout(400);g.click('#acc');g.click('#sw');g.fill('#an','علي');g.fill('#ap','wrong11');g.click('#ag1');g.wait_for_timeout(200);print('wrong',g.inner_text('#toast'));g.fill('#ap','secret1');g.click('#ag1');g.wait_for_timeout(400);print('in',g.inner_text('#sh h2'));g.click('#sh [data-x]')
    g.click('#online');g.click('#mk');g.wait_for_timeout(1500);print('room',g.evaluate("JSON.stringify(Object.values(D.rooms).slice(-1))"),g.locator('[data-u]').all_inner_texts());g.click('#sh [data-k=pub][data-v="0"]');g.wait_for_timeout(300);print('priv',g.evaluate("Object.values(D.rooms).slice(-1)[0].c===''"));g.screenshot(path='a4.png');g.click('#cl');g.wait_for_timeout(400);print('closed',g.evaluate("Object.keys(D.rooms).length"),errs,g.evaluate('[...(window.QD_MISS||[])]'))
    from PIL import Image
    c=Image.new('RGB',(1990,844))
    for i in range(5):c.paste(Image.open(f'a{i}.png'),(i*400,0))
    c.save('zz.png')

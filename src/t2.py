from playwright.sync_api import sync_playwright
U='http://127.0.0.1:8765/Qatifi-Deal.html'
with sync_playwright() as p:
    b=p.chromium.launch();P=[];errs=[]
    def page(o='{}',w=390):
        g=b.new_context(viewport={'width':w,'height':844}).new_page();i=len(P);g.on('pageerror',lambda e:errs.append((i,str(e))))
        g.add_init_script("window.QD_FAST=60;window.QD_NOFB=1;window.QD_BROKERS=['ws://127.0.0.1:9911','ws://127.0.0.1:9912'];if(!localStorage.getItem('qd3-opt'))localStorage.setItem('qd3-opt',JSON.stringify(Object.assign({v:5,time:12},%s)))"%o);g.goto(U);P.append(g);return g
    h=page("{st:2}");a=page("{lang:'en'}");c=page()
    h.click('#online');h.fill('#nme','علي');h.click('#mk');h.wait_for_timeout(1200);code=h.inner_text('.code')
    def join(g,n):g.click('#online');g.fill('#nme',n);g.fill('#cde',code.lower());g.click('#jn');g.wait_for_timeout(900)
    join(a,'حسين');join(c,'<b>x')
    # شات اللوبي
    a.fill('#sh #ci','هلا بالجميع <i>');a.click('#sh .cf .ic');h.wait_for_timeout(600);print('lobby chat',h.inner_text('#sh .cl').replace('\n','|'),'//',c.inner_text('#sh .cl').replace('\n','|'))
    # طرد وعودة
    k=page();join(k,'غريب');h.wait_for_timeout(400);print('seats',h.evaluate("QD.G.seats.length"));h.click('#sh [data-rm="3"]');k.wait_for_timeout(700);print('kick',k.is_visible('#home'),h.evaluate("QD.G.seats.length"))
    h.click('#ab');h.wait_for_timeout(200);h.screenshot(path='o0.png');h.click('#go');h.wait_for_timeout(1000)
    k.evaluate('sessionStorage.clear()');k.reload();k.wait_for_timeout(300)
    # متابع
    k.click('#online');k.fill('#nme','متابع');k.fill('#cde',code);k.click('#jn');k.wait_for_timeout(1200);print('started msg',k.inner_text('#sh h2'));k.click('#wt');k.wait_for_timeout(1500)
    print('spec',k.evaluate("[QD.G.mode,QD.G.v.spec,QD.G.v.P.map(p=>typeof p.hand),QD.G.v.opt.st]"),'eye',h.inner_text('#eye'),a.inner_text('#eye'));k.screenshot(path='o1.png')
    # الخلل: طلب على الكل، والضيف عنده بالمشمش
    BASE="const s=QD.G.s,E=QD.E;const id=a=>CARDS.find(c=>c.a===a).id,mv=(c,to)=>{for(const p of s.P){let i=p.hand.indexOf(c);if(i>=0)p.hand.splice(i,1);if(p.bank.includes(c))E.pull(p,c)}for(const L of[s.deck,s.disc]){const i=L.indexOf(c);if(i>=0)L.splice(i,1)}to.push(c)};s.P.forEach(p=>{p.hand=p.hand.filter(c=>{const k=['no','iron','magic','rev','pass','cheque','change','only'].includes(CARDS[c].a);if(k)s.disc.push(c);return!k});for(let k=0;k<2;k++){const c=s.deck.findIndex(c=>CARDS[c].k==='money');p.bank.push(s.deck.splice(c,1)[0])}});"
    h.evaluate("()=>{"+BASE+"mv(id('no'),s.P[2].hand);s.opt.time=0;s.cur=0;s.plays=3;mv(id('eid'),s.P[0].hand);s.pend=null;s.ver++;const e=E.act(s,0,{t:'play',c:id('eid')});if(e)throw e;window.B0=E.sum(s.P[2].bank);QD.play()}");c.wait_for_timeout(900)
    print('strip',c.inner_text('#rb p').replace('\n',' '));b0=c.locator('#hand button.can').first.bounding_box();c.mouse.move(b0['x']+30,b0['y']+60);c.mouse.down();c.mouse.move(b0['x']+30,b0['y']+20);c.mouse.move(195,250,steps=4);c.mouse.up();c.wait_for_timeout(900)
    print('refused',h.evaluate("[QD.G.s.P[2].bank.reduce((t,c)=>t+CARDS[c].v,0)===window.B0,QD.G.s.log.slice(-3).map(l=>l.k+':'+(l.a.q??''))]"));h.evaluate("()=>{QD.G.s.opt.time=1}")
    # شات أثناء اللعب
    a.evaluate("document.querySelector('#fd')?.click();document.querySelector('#t-chat').click()");a.fill('#chat #ci','كفو');a.locator('#chat #ci').press('Enter');h.wait_for_timeout(700);print('bubble',h.locator('.say.talk').count(),'badge',h.inner_text('#t-chat i'),'spec sees',k.locator('.say.talk').count());a.screenshot(path='o2.png');print('eye2',a.inner_text('#eye'));a.evaluate("document.querySelector('#cx').click()")
    step="""()=>{const Q=window.QD,v=Q.G?.v;if(!v)return 'nov';if(v.win!=null)return 'win'+v.win;if(v.spec)return v.ver;const me=v.me;const s={...v,P:v.P.map((p,i)=>i===me?p:{...p,hand:Array(p.hand).fill(148)})};
      const mine=v.pend?v.pend.T.some(x=>!x.done&&(x.st==='win'?!x.pass.includes(me)&&Q.E.react(v,me,x).length:x.pid===me)):v.cur===me;
      if(mine&&!Q.G.q){let m=Q.AI.move(s,me,3);if(m)Q.send(m)}return v.ver}"""
    def run(gs,n):
        r=None
        for j in range(n):
            r=[g.evaluate(step) for g in gs]
            if all(str(x).startswith('win') for x in r):break
            h.wait_for_timeout(70)
        return r
    print('mid',run([h,a,c,k],25));a.reload();a.wait_for_timeout(300);join(a,'حسين');a.wait_for_timeout(1000);print('guest reload',a.evaluate("QD.G.v?.me"))
    if h.evaluate("QD.G.s.win") is None:
        h.wait_for_timeout(700);h.reload();h.wait_for_timeout(400);print(h.inner_text('#cont'));h.click('#cont');h.wait_for_timeout(3500)
    print('spec back',k.evaluate("[QD.G.v.spec,QD.G.v.ver]"));print('end',run([h,a,c,k],2500),'host win',h.evaluate("QD.G.s.win"));h.wait_for_timeout(300);h.click('#ag');a.wait_for_timeout(1500);print('rematch',[g.evaluate("[QD.G.v.win,QD.G.v.turn]") for g in(h,a,c,k)])
    a.close();h.wait_for_timeout(36000);print('off',h.evaluate("QD.G.s.P.map(p=>p.off||0)"));print('end2',run([h,c,k],2500),'errs',errs,'miss',[g.evaluate('[...(window.QD_MISS||[])]') for g in(h,c,k)])

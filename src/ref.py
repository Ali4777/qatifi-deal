from playwright.sync_api import sync_playwright
U='file:///home/claude/qd/out/index.html'
BASE="const s=QD.G.s,E=QD.E;const id=a=>CARDS.find(c=>c.a===a).id,rid=()=>CARDS.find(c=>c.k==='rent').id,mv=(c,to)=>{for(const p of s.P){let i=p.hand.indexOf(c);if(i>=0)p.hand.splice(i,1);if(p.bank.includes(c))E.pull(p,c)}for(const L of[s.deck,s.disc]){const i=L.indexOf(c);if(i>=0)L.splice(i,1)}to.push(c)};s.P.forEach(p=>{p.hand=p.hand.filter(c=>{const k=['no','iron','magic','rev','pass','norent','stop','hold','awake','cheque','change','only'].includes(CARDS[c].a);if(k)s.disc.push(c);return!k})});s.P.forEach((p,i)=>{if(!p.bank.length)for(let k=0;k<2;k++){const c=s.deck.findIndex(c=>CARDS[c].k==='money');if(c>=0)p.bank.push(s.deck.splice(c,1)[0])}});if(!Object.keys(s.P[0].L).length){const c=s.deck.findIndex(c=>CARDS[c].k==='land'&&CARDS[c].gs.length===1);E.gain(s,s.P[0],s.deck.splice(c,1)[0])};s.pend=null;s.cur=1;s.plays=3;"
ok=0;bad=[]
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':390,'height':844});errs=[];g.on('pageerror',lambda e:errs.append(str(e)));g.add_init_script('window.QD_FAST=99999;localStorage.setItem("qd3-opt",JSON.stringify({v:5,ts:0}))');g.goto(U);g.click('#solo')
    def go(card,key,T,extra=''):
        g.evaluate("()=>{"+BASE+f"const w=mv(id('{card}'),s.P[0].hand);{extra}s.pend={{id:++s.pid,key:'{key}',from:1,card:{'rid()' if key=='rent' else f'''id('{key}')'''},g:'qatif',T:[{T}]}};s.last={{key:'{key}'}};s.ver++;E.settle(s);QD.play()}}");g.wait_for_timeout(80)
    def ck(n,c):
        global ok
        if c:ok+=1
        else:bad.append(n)
    last=lambda:g.evaluate("QD.G.s.log.slice(-4).map(l=>l.t).join(' / ')")
    me="{pid:0,amt:%d,st:'win',chain:[],pass:[]}";ot="{pid:2,amt:%d,st:'win',chain:[],pass:[]}"
    nm=g.evaluate("Object.fromEntries(Object.entries(NAMES).map(([k,v])=>[k,v.n]))")
    # 1: من لوحة الرد، على كل بطاقة رفض ضدي
    for c,key,amt in(('no','debt',5),('iron','debt',5),('no','eid',2),('no','rent',1),('norent','rent',2),('rev','debt',5),('pass','debt',5),('only','debt',50),('magic','rent',3)):
        go(c,key,me%amt);z=g.locator('#rb:not([hidden]) .btn.r');ck(f'{c}/{key} زر',z.count()>0)
        if z.count():
            g.locator('#rb .btn.r',has_text=nm[c]).first.click() if c!='magic' else z.first.click();g.wait_for_timeout(60)
            if c=='pass' and g.locator('#ov:not([hidden]) #sh [data-v]').count():g.locator('#sh [data-v]').first.click()
            ck(f'{c}/{key} تنفذ',not g.evaluate("(c)=>QD.G.s.P[0].hand.some(h=>CARDS[h].a===c)",c));print(c,key,'->',last()[-150:])
        if g.locator('#sh').is_visible():g.evaluate("document.querySelector('#ov').hidden=true")
    # 2: من اليد مباشرة، بعد «شوف الطاولة»
    for c,key,T in(('no','debt',me%5),('no','eid',ot%2),('iron','burn',ot%0),('norent','rent',me%1)):
        go(c,key,T)
        h=g.locator('#hand button.can');ck(f'يد {c}/{key} تنوّر',h.count()==1)
        pass
        if h.count():
            h.first.click();g.wait_for_timeout(60)
            pass
            g.locator('#sh .btn.r').first.click();g.wait_for_timeout(60);ck(f'يد {c}/{key} تنفذ',not g.evaluate("(c)=>QD.G.s.P[0].hand.some(h=>CARDS[h].a===c)",c));print('يد',c,key,'->',last()[-120:])
    go('no','debt',me%5)
    for c,key,T in(('no','debt',me%5),('no','rent',ot%2),('iron','burn',ot%0),('rev','eid',me%2),('stop','draw2','{pid:1,st:"win",chain:[],pass:[]}')):
        go(c,key,T);h=g.locator('#hand button.can').first;b0=h.bounding_box();g.mouse.move(b0['x']+30,b0['y']+60);g.mouse.down();g.mouse.move(b0['x']+30,b0['y']+20);g.mouse.move(195,250,steps=4);g.mouse.up();g.wait_for_timeout(80)
        ck(f'سحب {c}/{key}',not g.evaluate("(c)=>QD.G.s.P[0].hand.some(h=>CARDS[h].a===c)",c))
    print('ok',ok,'bad',bad,'errs',errs)

from playwright.sync_api import sync_playwright
U='file:///home/claude/qd/out/index.html'
with sync_playwright() as p:
    b=p.chromium.launch()
    for nme,w,h in(('m',390,844),('d',1280,800)):
        g=b.new_page(viewport={'width':w,'height':h});errs=[];g.on('pageerror',lambda e:errs.append(str(e)))
        g.add_init_script('window.QD_FAST=25');g.goto(U);g.wait_for_timeout(300);g.screenshot(path=f't-{nme}0.png')
        g.click('#solo');g.wait_for_timeout(150)
        step="""()=>{const{G,AI,E,send}=QD;if(G.s.win!=null)return 'win';if(E.waiting(G.s).includes(0))send(AI.move(G.s,0,3));return G.s.turn}"""
        for i in range(500):
            t=g.evaluate(step);g.wait_for_timeout(30)
            if t=='win' or(t>=17 and g.evaluate("QD.G.s.cur===0&&!QD.G.s.pend&&QD.G.s.plays===3&&QD.G.s.win==null")):break
        g.screenshot(path=f't-{nme}1.png')
        # سيناريوهات
        base="const s=QD.G.s,E=QD.E;s.win=null;s.auc=[];const id=a=>CARDS.find(c=>c.a===a).id,mv=(c,to)=>{for(const p of s.P){let i=p.hand.indexOf(c);if(i>=0)p.hand.splice(i,1);if(p.bank.includes(c))E.pull(p,c)}for(const L of[s.deck,s.disc]){const i=L.indexOf(c);if(i>=0)L.splice(i,1)}to.push(c)};"
        g.evaluate("()=>{"+base+"mv(id('no'),s.P[0].hand);mv(id('rev'),s.P[0].hand);s.P.forEach((p,i)=>{if(i)p.hand=p.hand.filter(c=>!['no','iron','magic'].includes(CARDS[c].a))});s.cur=1;s.pend={id:++s.pid,key:'debt',from:1,card:id('debt'),T:[{pid:0,amt:5,st:'win',chain:[],pass:[]}]};s.ver++;QD.play()}")
        g.wait_for_timeout(120);g.screenshot(path=f't-{nme}2.png')
        g.evaluate("()=>{"+base+"s.pend={id:++s.pid,key:'debt',from:1,card:id('debt'),T:[{pid:2,amt:5,st:'win',chain:[],pass:[]}]};s.ver++;QD.play()}")
        g.wait_for_timeout(120);g.screenshot(path=f't-{nme}3.png')
        for i in range(1500):
            if g.evaluate(step)=='win':break
            g.wait_for_timeout(25)
        g.wait_for_timeout(200);g.screenshot(path=f't-{nme}4.png');print(nme,g.evaluate(step),errs,g.evaluate("document.documentElement.scrollWidth"))

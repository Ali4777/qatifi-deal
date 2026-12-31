from playwright.sync_api import sync_playwright
U='file:///home/claude/qd/out/index.html'
with sync_playwright() as p:
    b=p.chromium.launch();errs=[];bad=[]
    g=b.new_page(viewport={'width':390,'height':844});g.on('pageerror',lambda e:errs.append(str(e)));g.add_init_script('window.QD_FAST=3;');g.goto(U)
    for k in ['buy','b_fun','b_sea','mix','copy','magic','debt','burn','seize','auction','getj']:
        ok=False
        for t in range(6):
            g.evaluate("home=0");g.reload();g.click('#solo')
            g.evaluate("""(k)=>{const s=QD.G.s,E=QD.E;s.opt.need=99;s.opt.time=1;s.cur=0;s.pend=null;s.plays=3;s.last={key:'eid'};
             for(const p of s.P){for(let i=0;i<9;i++){const c=s.deck.findIndex(c=>CARDS[c].k==='land');if(c>=0)E.gain(s,p,s.deck.splice(c,1)[0])}for(let i=0;i<3;i++){const c=s.deck.findIndex(c=>CARDS[c].k==='money');if(c>=0)p.bank.push(s.deck.splice(c,1)[0])}}
             const j=s.deck.findIndex(c=>CARDS[c].k==='joker');if(j>=0)E.gain(s,s.P[1],s.deck.splice(j,1)[0]);
             if(k.startsWith('b_')){for(const c of CARDS.filter(c=>c.k==='land'&&c.gs.length===1&&c.gs[0]==='safwa')){for(const L of[s.deck,s.disc,...s.P.map(p=>p.hand)]){const i=L.indexOf(c.id);if(i>=0)L.splice(i,1)}for(const p of s.P)if(E.where(p,c.id))E.pull(p,c.id);E.put(s.P[0],c.id,'safwa')}}
             const id=CARDS.find(c=>c.a===k).id;for(const L of[s.deck,s.disc,...s.P.map(p=>p.hand),...s.P.map(p=>p.bank)]){const i=L.indexOf(id);if(i>=0)L.splice(i,1)}s.P[0].hand=[id];s.ver++;QD.play();window.L0=s.log.at(-1).i}""",k)
            g.click('#hand button')
            if not g.locator('#pl').count():continue
            g.click('#pl')
            for i in range(8):
                L=g.locator('#sh .acts button, #sh .pick button')
                if g.locator('#ov').is_hidden() or not L.count():break
                L.nth(t%L.count()).click()
            g.wait_for_timeout(20)
            txt=g.evaluate("QD.G.s.log.filter(l=>l.i>L0).map(l=>l.k).slice(0,2).join(' // ')")
            if 'play' in txt:ok=True;print(k,txt);break
        if not ok:bad.append(k)
    print('bad',bad,'errs',errs)

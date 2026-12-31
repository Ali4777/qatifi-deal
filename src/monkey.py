from playwright.sync_api import sync_playwright
import random
U='file:///home/claude/qd/out/index.html'
JS="""(n)=>{let k=0;const S=(window.__seen=window.__seen||{});for(let i=0;i<n;i++){const s=QD.G?.s;if(!s)return 'home';
 const vis=[...document.querySelectorAll(!document.querySelector('#ov').hidden?'#sh button:not(:disabled)':(!document.querySelector('#rb').hidden?'#rb button':'#bar button,#hand button,#hand button,#mine button,#auc button,.seat'))].filter(b=>!['hm','q','t-set'].includes(b.id)&&!b.closest('#top'));
 if(s.win!=null){return 'win'}
 if(!vis.length)return 'none';const b=vis[Math.floor(Math.random()*vis.length)];if(b.id==='end'&&s.plays&&Math.random()<.8)continue;const before=s.last;b.click();if(QD.G.s.last!==before&&QD.G.s.last&&QD.G.s.cur===0)S[QD.G.s.last.key]=(S[QD.G.s.last.key]||0)+1;k++}return k}"""
with sync_playwright() as p:
    b=p.chromium.launch();tot={};errs=[];wins=0
    for game in range(8):
        g=b.new_page(viewport={'width':390,'height':844});g.on('pageerror',lambda e:errs.append(str(e)))
        g.add_init_script('window.QD_FAST=4');g.goto(U);n=random.choice([1,2,3,5]);g.click(f'[data-k=n][data-v="{n}"]');g.click('[data-k=need][data-v="4"]');g.click('#solo')
        # يد كبيرة متنوعة عشان نغطي كل البطاقات
        g.evaluate("()=>{const s=QD.G.s;s.P[0].hand.push(...s.deck.splice(0,30));for(const p of s.P)for(let i=0;i<6;i++){const c=s.deck.findIndex(c=>CARDS[c].k==='land');if(c>=0)QD.E.gain(s,p,s.deck.splice(c,1)[0])}s.opt.need=99;s.ver++;QD.play()}")
        r=None
        for i in range(500):
            r=g.evaluate(JS,12);g.wait_for_timeout(8)
            if i%6==0:g.evaluate("()=>{const s=QD.G.s;if(!s.pend&&s.cur===0&&document.querySelector('#ov').hidden){s.plays=Math.max(s.plays,3);while(s.P[0].hand.length<14&&s.disc.length+s.deck.length>20){const L=s.deck.length>10?s.deck:s.disc;const j=L.findIndex(c=>CARDS[c].k==='act'&&Math.random()<.2);s.P[0].hand.push(L.splice(j<0?0:j,1)[0])}s.ver++;QD.play()}}")
            if r=='win':wins+=1;break
        for k,v in(g.evaluate("window.__seen||{}")).items():tot[k]=tot.get(k,0)+v
        g.close()
    print(len(tot),'missing',[k for k in 'debt vip eid again burn zakat take seize auction swap buy steal2 half shield b_fun b_mall b_sea b_fort set lock pick sleep one draw2 party mix renew trade grab peek nodraw back getj rent rentany'.split() if k not in tot]);print('wins',wins,'errs',set(errs));print(tot)

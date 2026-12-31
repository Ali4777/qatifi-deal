from playwright.sync_api import sync_playwright
import sh5
with sync_playwright() as p:
    b=p.chromium.launch()
    for stg in(1,2):
        c=b.new_context(viewport={'width':390,'height':844},has_touch=True,is_mobile=True);g=c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)));g.add_init_script('window.QD_FAST=99999;localStorage.setItem("qd3-opt",JSON.stringify({v:5,st:%d,foes:[0,1,3,4,5]}))'%stg)
        g.goto('http://127.0.0.1:8765/index.html');g.tap('#solo');g.wait_for_timeout(200);s=c.new_cdp_session(g)
        T=lambda t,x=None,y=None:s.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':[] if x is None else [{'x':x,'y':y}]})
        def prep(**o):g.evaluate(sh5.PREP,o);g.wait_for_timeout(1500);g.evaluate("window.S=()=>JSON.stringify([QD.G.s.P[0].bank.length,Object.values(QD.G.s.P[0].L).flat().length,QD.G.s.P[0].hand.length,QD.G.s.last?.key,QD.G.s.plays])")
        box=lambda sel:g.locator(sel).first.bounding_box()
        def mv(x,y,X,Y,hold=0):
            T('touchStart',x,y)
            if hold:g.wait_for_timeout(hold)
            for i in range(1,9):T('touchMove',x+(X-x)*i/8,y+(Y-y)*i/8);g.wait_for_timeout(16)
        prep();h=box('#hand button');print('start',g.evaluate('S()'))
        m=box('#mine');mv(h['x']+50,h['y']+70,m['x']+m['width']/2,m['y']+50);g.wait_for_timeout(60);print('zones',g.locator('#dz .z.hot').all_inner_texts());T('touchEnd');g.wait_for_timeout(150);print('land',g.evaluate('S()'))
        k=g.evaluate("()=>{const b=[...document.querySelectorAll('#hand button')].find(b=>CARDS[+b.dataset.v].k==='money');b.scrollIntoView({inline:'center'});const r=b.getBoundingClientRect();return [r.x+r.width/2,r.y+60]}");q=box('#bank button')
        mv(*k,q['x']+50,q['y']+50,hold=260);g.screenshot(path='z-t.png');T('touchEnd');g.wait_for_timeout(150);print('bank by hold',g.evaluate('S()'))
        g.evaluate("document.querySelector('#hand').scrollLeft=0");x0=g.evaluate("document.querySelector('#hand').scrollLeft");h=box('#hand button');mv(h['x']+20,h['y']+70,h['x']+240,h['y']+72);T('touchEnd');g.wait_for_timeout(300);print('scroll',x0,g.evaluate("document.querySelector('#hand').scrollLeft"),g.evaluate('S()'))
        prep(h=['debt','no']);k=g.evaluate("()=>{const b=[...document.querySelectorAll('#hand button')].find(b=>CARDS[+b.dataset.v].a==='debt');b.scrollIntoView({inline:'center'});const r=b.getBoundingClientRect();return [r.x+r.width/2,r.y+60]}");f=box('.bust[data-i="2"]')
        mv(*k,f['x']+f['width']/2,f['y']+f['height']/2);T('touchEnd');g.wait_for_timeout(200);print('on player',g.evaluate('S()'),g.evaluate("[QD.G.s.pend?.T[0].pid,QD.G.s.log.at(-1).k]"))
        prep(p='me',cur=1);k=box('#hand button.can');mv(k['x']+50,k['y']+60,195,260);T('touchEnd');g.wait_for_timeout(200);print('refuse',g.evaluate("QD.G.s.log.slice(-2).map(l=>l.k+(l.a.k||''))"))
        g.tap('#hand button');g.wait_for_timeout(200);print('tap sheet',g.is_visible('#sh .big1'),E);c.close();break

from playwright.sync_api import sync_playwright
import sys
U='file:///home/claude/qd/out/index.html'
with sync_playwright() as p:
    b=p.chromium.launch()
    for nme,w,h,ns in(('m',390,844,(1,3,5)),('d',1280,800,(1,3,5)),('s',390,664,(4,5)),('w',1920,1000,(3,5)),('t',800,1100,(4,)),('l',1366,650,(5,))):
        for n in ns:
            g=b.new_page(viewport={'width':w,'height':h});errs=[];g.on('pageerror',lambda e:errs.append(str(e)));g.add_init_script('window.QD_FAST=15');g.goto(U);g.click(f'[data-k=n][data-v="{n}"]');g.wait_for_timeout(200)
            if n==3:g.screenshot(path=f't-{nme}0.png')
            g.click('#solo')
            for i in range(600):
                t=g.evaluate("()=>{const{G,AI,E,send}=QD;if(G.s.win!=null)return 'win';if(G.s.turn>=%d&&G.s.cur===0&&!G.s.pend&&G.s.plays<3&&!QD.stop){return 'ok'}if(E.waiting(G.s).includes(0))send(AI.quick(G.s,0,3));return 0}"%(n*3+7));g.wait_for_timeout(12)
                if t:break
            g.wait_for_timeout(600);g.screenshot(path=f't-{nme}{n}x.png');print(nme,n,t,errs,g.evaluate("[document.documentElement.scrollWidth,document.querySelector('#scene').className,0]"))

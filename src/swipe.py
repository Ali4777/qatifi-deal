from playwright.sync_api import sync_playwright
import sh5
with sync_playwright() as p:
    b=p.chromium.launch()
    for lg,d in(('en',-1),('ar',1)):
      for y in(700,770):
        c=b.new_context(viewport={'width':390,'height':844},has_touch=True,is_mobile=True);g=c.new_page();g.add_init_script('window.QD_FAST=99999;localStorage.setItem("qd3-opt",JSON.stringify({v:5,lang:"%s",foes:[0,1,3,4,5]}))'%lg)
        g.goto('http://127.0.0.1:8765/index.html');g.tap('#solo');g.evaluate(sh5.PREP,{});g.wait_for_timeout(1500);s=c.new_cdp_session(g)
        g.evaluate("window.EV=[];for(const e of['pointerdown','pointermove','pointercancel','pointerup','touchmove'])addEventListener(e,x=>EV.push(e+(x.cancelable?'':'~')),true)")
        x0=300 if d<0 else 90
        s.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':x0,'y':y}]})
        for i in range(12):s.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':x0+d*i*15,'y':y}]});g.wait_for_timeout(16)
        s.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]});g.wait_for_timeout(400);print(lg,y,g.evaluate("document.querySelector('#hand').scrollLeft"),g.evaluate("[document.querySelector('#ghost')?1:0,EV.join(' ').slice(0,200)]"))

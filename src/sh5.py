import sys
from playwright.sync_api import sync_playwright
U='file:///home/claude/qd/out/index.html'
PREP="""(o)=>{const s=QD.G.s,E=QD.E;s.opt.time=0;s.P.forEach((p,i)=>{for(let k=0;k<(o.l||5);k++){const c=s.deck.findIndex(c=>CARDS[c].k==='land');if(c>=0)E.gain(s,p,s.deck.splice(c,1)[0])}for(let k=0;k<3;k++){const c=s.deck.findIndex(c=>CARDS[c].k==='money');if(c>=0)p.bank.push(s.deck.splice(c,1)[0])}});
 const id=a=>CARDS.find(c=>c.a===a).id,mv=(c,to)=>{for(const p of s.P){let i=p.hand.indexOf(c);if(i>=0)p.hand.splice(i,1);if(p.bank.includes(c))E.pull(p,c)}for(const L of[s.deck,s.disc]){const i=L.indexOf(c);if(i>=0)L.splice(i,1)}to.push(c)};
 s.disc.push(...s.P[0].hand.splice(0));for(const a of o.h||['no','only','rev','b_fort'])mv(id(a),s.P[0].hand);for(const k of['rent','land','money']){const c=CARDS.find(c=>c.k===k&&!s.P[0].hand.includes(c.id)).id;mv(c,s.P[0].hand)}
 s.pend=null;s.win=null;s.opt.need=o.need||4;s.cur=o.cur??0;s.plays=3;if(o.p)s.pend={id:++s.pid,key:'debt',from:1,card:id('debt'),T:[{pid:o.p==='me'?0:2,amt:5,st:'win',chain:[],pass:[]}]};s.ver++;QD.play()}"""
def go(b,name,w,h,o={},opt={},click=None,touch=False):
    c=b.new_context(viewport={'width':w,'height':h},has_touch=touch,is_mobile=touch);g=c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)))
    g.add_init_script('window.QD_FAST=99999;localStorage.setItem("qd3-opt",JSON.stringify(%s))'%__import__('json').dumps({'v':5,'foes':[0,1,3,14,16],**opt}))
    g.goto(U);g.wait_for_timeout(900)
    if o is not None:
        g.click('#solo');g.wait_for_timeout(200);g.evaluate(PREP,o);g.wait_for_timeout(700)
    if click:click(g)
    g.screenshot(path=f'z-{name}.png');print(name,E,g.evaluate('document.documentElement.scrollWidth'),list(g.evaluate('[...(window.QD_MISS||[])]')));c.close()
if __name__=='__main__':
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--use-gl=swiftshader'])
        exec(open(sys.argv[1]).read())

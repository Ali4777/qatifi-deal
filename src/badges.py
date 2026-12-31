# 50 بادج: 5 درجات × 10
import json,math,base64
from playwright.sync_api import sync_playwright
K=json.load(open('/tmp/em/node_modules/@iconify-json/fluent-emoji/icons.json'))['icons'];L=json.load(open('badges.json'))
T=[('#8a4b22','#e39a5c','#5a2c10','#ffe0bd'),('#6d7c90','#e6eef8','#3d4a5c','#ffffff'),('#b57a12','#ffd95c','#6e4304','#fff6cf'),('#0b7a5a','#4ff0b0','#04402f','#d8fff0'),('#5a2bd0','#8fd0ff','#25106b','#ffffff')]
def pol(n,r,rot=0,r2=None):
    P=[]
    for i in range(n*(2 if r2 else 1)):
        R=r if not r2 or i%2==0 else r2;a=2*math.pi*i/(n*(2 if r2 else 1))+rot;P.append(f'{64+R*math.sin(a):.1f},{60-R*math.cos(a):.1f}')
    return ' '.join(P)
def badge(i):
    t,k=divmod(i,10);a,b,c,h=T[t];n,_,_=L[i];ic=K[n];s=base64.b64encode(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {ic.get("width",32)} {ic.get("height",32)}">{ic["body"]}</svg>'.encode()).decode()
    g=f'<defs><linearGradient id="g{i}" x1="0" y1="0" x2=".6" y2="1"><stop offset="0" stop-color="{b}"/><stop offset=".55" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient><radialGradient id="r{i}" cy=".35"><stop offset="0" stop-color="{h}"/><stop offset=".5" stop-color="{b}"/><stop offset="1" stop-color="{a}"/></radialGradient></defs>'
    sh={0:lambda r:f'<circle cx="64" cy="60" r="{r}"',1:lambda r:f'<path d="M64 {60-r}C{64+r*.5} {60-r*.8} {64+r*.8} {60-r*.8} {64+r*.95} {60-r*.72}V{60+r*.15}C{64+r*.95} {60+r*.7} {64+r*.4} {60+r*.95} 64 {60+r*1.08}C{64-r*.4} {60+r*.95} {64-r*.95} {60+r*.7} {64-r*.95} {60+r*.15}V{60-r*.72}C{64-r*.8} {60-r*.8} {64-r*.5} {60-r*.8} 64 {60-r}z"',2:lambda r:f'<polygon points="{pol(6,r)}"',3:lambda r:f'<polygon points="{pol(12,r,0,r*.87)}"',4:lambda r:f'<polygon points="{pol(8,r*1.02,0,r*.80)}"'}[t]
    o=g
    if t>=2:o+=''.join(f'<path d="M{64+s*30} {66}q{s*28} {-10-j*9} {s*30} {-26+j*9}q{s*-4} {24} {s*-30} {30}z" fill="{b}" stroke="{c}" stroke-width="2"/>' for s in(-1,1) for j in range(t-1))
    if t==1:o+=f'<path d="M34 84l-10 34 16-6 10 12 8-30zM94 84l10 34-16-6-10 12-8-30z" fill="{"#c5262c" if k<5 else "#2b49c4"}" stroke="{c}" stroke-width="2"/>'
    o+=sh(54)+f' fill="{c}"/>'+sh(51)+f' fill="url(#g{i})"/>'+sh(42)+f' fill="{c}"/>'+sh(39.5)+f' fill="url(#r{i})"/>'
    o+=f'<image href="data:image/svg+xml;base64,{s}" x="38" y="32" width="52" height="52"/>'
    m=k%5+1
    for j in range(m):
        x=64+(j-(m-1)/2)*13;P=' '.join(f'{x+(6.5 if q%2==0 else 2.9)*math.sin(q*math.pi/5):.1f},{99-(6.5 if q%2==0 else 2.9)*math.cos(q*math.pi/5)+abs(j-(m-1)/2)*-2.2:.1f}' for q in range(10));o+=f'<polygon points="{P}" fill="{"#fff3b0" if k<5 else "#ffffff"}" stroke="{c}" stroke-width="2.4" stroke-linejoin="round" paint-order="stroke"/>'
    return f'<svg width="128" height="128" viewBox="0 0 128 128" style="filter:drop-shadow(0 3px 3px #0008)">{o}</svg>'
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1280,'height':640});g.set_content('<style>body{margin:0;display:grid;grid-template-columns:repeat(10,128px);background:transparent}</style>'+''.join(badge(i) for i in range(50)));g.wait_for_timeout(800);g.screenshot(path='/tmp/bd.png',omit_background=True)
from PIL import Image
import os;os.makedirs('av',exist_ok=True);im=Image.open('/tmp/bd.png');im.save('av/badges.webp','WEBP',quality=84,method=6);print(os.path.getsize('av/badges.webp')//1024,'KB');c=Image.new('RGBA',im.size,(30,60,60,255));c.alpha_composite(im);c.convert('RGB').save('/tmp/bd2.png')

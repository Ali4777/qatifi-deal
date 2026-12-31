import json,base64,re,sys,os
NEED=set()
from playwright.sync_api import sync_playwright
I=json.load(open('/tmp/em/node_modules/@iconify-json/fluent-emoji/icons.json'));K=I['icons'];used=set()
def raw(n,s):
    k=K[n];b=base64.b64encode(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {k.get("width",32)} {k.get("height",32)}">{k["body"]}</svg>'.encode()).decode()
    return f'<image href="data:image/svg+xml;base64,{b}" x="{-s/2}" y="{-s/2}" width="{s}" height="{s}"/>'
def note(s):return f'<g transform="scale({s/40})"><rect x="-19" y="-9" width="38" height="22" rx="2.500" fill="#17633c"/><rect x="-19" y="-12" width="38" height="22" rx="2.500" fill="#2f9e62"/><rect x="-16.500" y="-9.500" width="33" height="17" rx="1.500" fill="none" stroke="#bfe8cd" stroke-width="1"/><circle cy="-1" r="6.500" fill="#d9f3e2"/><g transform="translate(0 -1)">{raw("palm-tree",11)}</g></g>'
def em(n,x,y,s=40,r=0,fl=1):
    G=lambda b:f'<g transform="translate({x} {y}) rotate({r}) scale({fl} 1)">{b}</g>'
    if n=='dollar-banknote':return G(note(s))
    if n=='money-with-wings':return G(f'<g transform="translate({-s*.42} {-s*.1}) scale(-1 1)">{raw("wing",s*.6)}</g><g transform="translate({s*.42} {-s*.1})">{raw("wing",s*.6)}</g>'+note(s*.8))
    if n=='money-bag':return G(raw(n,s)+f'<circle cy="{s*.14}" r="{s*.19}" fill="#ffd45c" stroke="#b9791b" stroke-width="{s*.02}"/><g transform="translate(0 {s*.14})">{raw("palm-tree",s*.3)}</g>')
    if n=='bank':return G(raw(n,s)+f'<circle cy="{-s*.215}" r="{s*.105}" fill="#ffd45c"/><g transform="translate(0 {-s*.215})">{raw("palm-tree",s*.17)}</g>')
    if n=='prohibited':return G(f'<circle r="{s*.42}" fill="none" stroke="#fff" stroke-width="{s*.17}"/><path d="M{-s*.3} {-s*.3}L{s*.3} {s*.3}" stroke="#fff" stroke-width="{s*.17}"/><circle r="{s*.42}" fill="none" stroke="#e02b34" stroke-width="{s*.11}"/><path d="M{-s*.3} {-s*.3}L{s*.3} {s*.3}" stroke="#e02b34" stroke-width="{s*.11}"/>')
    if n not in K:raise SystemExit('no icon '+n)
    used.add(n);k=K[n];w=k.get('width',32);b=base64.b64encode(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {w} {k.get("height",32)}">{k["body"]}</svg>'.encode()).decode()
    return f'<g transform="translate({x} {y}) rotate({r}) scale({fl} 1)"><image href="data:image/svg+xml;base64,{b}" x="{-s/2}" y="{-s/2}" width="{s}" height="{s}"/></g>'
def c(i,e,x,y,s=70,fl=1,r=0):
    i=19 if i==20 else 18 if i==19 else i;e='happy' if e=='love' else e;f=f'/home/claude/qd/r3/out/{i}-{e}.png';NEED.add(f)
    b=base64.b64encode(open(f,'rb').read()).decode() if os.path.exists(f) else ''
    return f'<g transform="translate({x} {y}) rotate({r}) scale({fl*s/100} {s/100})"><image href="data:image/png;base64,{b}" x="-70" y="-58" width="140" height="140"/></g>'
def card(x,y,r=0,s=1,col='#0f6a70',t=''):return f'<g transform="translate({x} {y}) rotate({r}) scale({s})"><rect x="-13" y="-18" width="26" height="36" rx="3.500" fill="#fff" stroke="#10262b" stroke-width="1.200"/><rect x="-10" y="-15" width="20" height="30" rx="2" fill="{col}"/><path d="M0-9l6 9-6 9-6-9z" fill="#ffc928"/>{t}</g>'
def burst(a,b,n=14):
    import math
    return f'<rect width="150" height="105" fill="{a}"/>'+''.join(f'<path d="M75 52L{75+130*math.cos(i/n*6.2832):.1f} {52+130*math.sin(i/n*6.2832):.1f}L{75+130*math.cos((i+.5)/n*6.2832):.1f} {52+130*math.sin((i+.5)/n*6.2832):.1f}z" fill="{b}"/>' for i in range(n))
def room(a,b):return f'<rect width="150" height="105" fill="{a}"/><rect y="78" width="150" height="27" fill="{b}"/>'
def sky(a='#bfe6f5',g='#e2c48f',y=74):return f'<rect width="150" height="105" fill="{a}"/><path d="M0 {y}q40-9 80-3t70-2v40H0z" fill="{g}"/>'
def sea(y,a='#1b93a8',b='#11707f'):
    w=lambda y,c:f'<path d="M0 {y}q9-5 18.750 0t18.750 0 18.750 0 18.750 0 18.750 0 18.750 0 18.750 0 18.750 0V105H0z" fill="{c}"/>'
    return w(y,a)+w(y+10,b)
def tx(s,x,y,z=26,f='#fff',st='#10262b',r=0,ft='Lalezar'):return f'<text transform="translate({x} {y}) rotate({r})" text-anchor="middle" direction="{'ltr' if s[0] in '×+' else 'rtl'}" font-family="{ft},Tajawal" font-weight="900" font-size="{z}" fill="{f}" stroke="{st}" stroke-width="{z*.16}" paint-order="stroke" stroke-linejoin="round">{s}</text>'
def arr(d,col='#e2483a',w=6):return f'<path d="{d}" fill="none" stroke="#fff" stroke-width="{w+4}" stroke-linecap="round" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def fort(x,y,s=1):return f'''<g transform="translate({x} {y}) scale({s})"><path d="M-34 0V-34H34V0z" fill="#d9ab6c"/><path d="M-34-34v-6h7v4h6v-4h7v4h6v-4h8v4h7v-4h7v4h6v-4h7v4h7v6z" fill="#d9ab6c"/><path d="M-52 0l3-52h20l3 52zM52 0l-3-52H29l-3 52z" fill="#c08d4e"/><path d="M-51-52v-7h5v4h4v-4h6v4h4v-4h5v7zM51-52v-7h-5v4h-4v-4h-6v4h-4v-4h-5v7z" fill="#c08d4e"/><path d="M-10 0v-18a10 11 0 0 1 20 0V0z" fill="#6b3a1e"/><path d="M0-28V0M-9-14H9" stroke="#3f200e" stroke-width="1.500"/><path d="M-41-38h4v11h-4zM37-38h4v11h-4zM-26-25h4v8h-4zM22-25h4v8h-4z" fill="#5a2f1c"/><path d="M-34-4H34" stroke="#0002" stroke-width="5"/></g>'''
def mud(x,y,s=1,col='#dcb07a'):return f'''<g transform="translate({x} {y}) scale({s})"><path d="M-18 0V-34H18V0z" fill="{col}"/><path d="M-20-34h40v-4h-5v-3h-5v3h-7v-3h-6v3h-7v-3h-5v3h-5z" fill="{col}"/><path d="M-6 0v-13a6 6 0 0 1 12 0V0z" fill="#3f7f86"/><path d="M-14-28h7v9h-7zM7-28h7v9H7z" fill="#5a2f1c"/><path d="M-10.500-28v9M10.500-28v9M-14-23.500h7M7-23.500h7" stroke="{col}" stroke-width="1.200"/><path d="M-14-37l-5 0M-5-37" stroke="#5a2f1c"/></g>'''
def table(x,y,r,s=1):return f'<g transform="translate({x} {y}) rotate({r}) scale({s})"><path d="M-26-3h52v6h-52z" fill="#9a5b2c"/><path d="M-26-3h52v2.500h-52z" fill="#c67e45"/><path d="M-21 3h5l-2 22h-4zM21 3h-5l2 22h4z" fill="#7a431e"/></g>'
def blend(x,y,s=1):return f'<g transform="translate({x} {y}) scale({s})"><path d="M-22-44h44l-6 48h-32z" fill="#d8f1f7" opacity=".75" stroke="#7fb3c2" stroke-width="1.500"/>{card(-6,-22,-35,.62,"#c5352a")}{card(7,-20,28,.62,"#1f8f66")}{card(0,-8,80,.62,"#5a2f8f")}<path d="M-25-50h50v7h-50z" fill="#37474f"/><path d="M-6-55H6v6H-6z" fill="#37474f"/><path d="M-18 4h36l5 22h-46z" fill="#e2483a"/><circle cy="15" r="5.500" fill="#fff"/><path d="M0 15l3-3" stroke="#10262b" stroke-width="1.500"/><path d="M22-36h9v26l-12 4" fill="none" stroke="#9cc7d3" stroke-width="4"/></g>'
def shop(x,y,s=1):return f'<g transform="translate({x} {y}) scale({s})"><path d="M-24-26h48V0h-48z" fill="#a8703a"/><path d="M-20-14h40V0h-40z" fill="#7a4a22"/>'+''.join(f'<path d="M{-28+i*8}-40h8v14a4 4 0 0 1-8 0z" fill="{"#c5352a" if i%2 else "#fff"}"/>' for i in range(7))+'</g>'
b2=lambda s:s
A={
'debt':burst('#ffb347','#ffc46e')+c(0,'angry',58,60,84)+em('backhand-index-pointing-left',114,62,36,0,-1)+em('money-with-wings',112,26,34)+tx('؟',24,42,40,'#fff','#c5352a',-8,'Tajawal'),
'vip':room('#9fd8b8','#4d9a72')+em('bank',50,52,62)+c(16,'laugh',101,62,72)+em('money-bag',56,86,32)+em('dollar-banknote',22,24,28,-15)+em('dollar-banknote',80,20,24,12),
'eid':burst('#ff8fb1','#ffa9c4')+c(3,'happy',52,62,80)+em('wrapped-gift',105,72,46)+em('dollar-banknote',103,36,34,-14)+em('balloon',20,30,30)+em('sparkles',134,24,24)+em('candy',22,84,26),
'again':burst('#4cc3c9','#66d0d5')+c(8,'happy',75,57,70)+arr('M35 78A46 46 0 0 1 48 16M38 30L50 14 32 8','#ffc928',8)+arr('M115 28A46 46 0 0 1 102 90M112 76L100 92 118 98','#ffc928',8),
'change':room('#cfe3ff','#8fb2e8')+c(12,'wink',48,58,78)+em('receipt',112,34,44,8)+em('coin',84,78,24)+em('coin',106,84,24)+em('coin',96,66,24)+em('palm-up-hand',98,96,44),
'dbl':burst('#ffd24a','#ffdf79')+em('money-bag',44,66,52)+em('money-bag',102,58,68)+tx('×2',75,50,34,'#fff','#c5352a',-6,'Tajawal')+em('sparkles',134,82,24)+em('chart-increasing',20,26,28),
'cheque':room('#e6d5ff','#a988d8')+c(10,'cool',48,58,82)+f'<g transform="translate(103 56) rotate(-10)"><rect x="-32" y="-18" width="64" height="36" rx="3" fill="#fff" stroke="#5a2f8f" stroke-width="2"/><path d="M-26-10h26M-26-3h40M8 11q5-9 8-2t8-3" fill="none" stroke="#5a2f8f" stroke-width="2" stroke-linecap="round"/></g>'+em('fountain-pen',122,80,34),
'burn':'<rect width="150" height="105" fill="#3a1520"/>'+em('fire',38,44,64)+em('fire',112,46,64)+em('fire',75,28,60)+em('bank',75,62,62)+em('fire',48,86,36)+em('fire',103,86,36)+em('dollar-banknote',22,18,24,-20)+em('dollar-banknote',130,16,24,20),
'zakat':room('#ffe3b0','#d9a45c')+c(4,'sad',75,54,78)+em('coin',24,30,26)+em('coin',126,28,26)+em('coin',18,58,22)+em('coin',132,56,22)+em('open-hands',75,92,40)+arr('M34 38L44 44','#1f7a52',4)+arr('M116 38L106 44','#1f7a52',4),
'rev':burst('#e2483a','#ee6457')+c(2,'angry',48,58,78)+table(104,50,152,1.15)+card(92,20,-30,.6,'#1f7a52')+card(122,24,25,.6,'#5a2f8f')+card(130,74,60,.55,'#2b49c4')+em('dollar-banknote',74,16,22,-20)+em('collision',86,82,26),
'iron':burst('#161a1e','#2b3238')+c(17,'angry',62,56,92)+em('raised-hand',114,60,54)+em('high-voltage',22,26,30)+em('high-voltage',136,20,24,20)+em('fire',18,86,30),
'no':burst('#c5262c','#d63d42')+c(0,'smug',56,58,84)+em('raised-hand',108,62,56)+em('cross-mark',118,22,28)+em('right-anger-bubble',22,22,28),
'norent':room('#c7ecd9','#79b996')+em('house',98,56,56)+em('prohibited',98,56,68)+c(14,'cool',44,60,78),
'only':room('#ffe0c9','#d99a6c')+c(8,'sad',75,48,74)+em('purse',50,86,36)+em('coin',82,90,20)+em('coin',98,84,20)+em('coin',94,96,20)+tx('؟',128,46,40,'#fff','#a8500c',8,'Tajawal'),
'silent':burst('#27384a','#33475c')+c(5,'calm',66,56,88)+em('shushing-face',116,34,38)+em('index-pointing-up',66,82,34)+em('muted-speaker',22,28,28),
'awake':burst('#ffe05c','#fff08f')+em('sun',22,22,34)+c(8,'shock',68,58,84)+em('alarm-clock',116,60,46,10)+em('double-exclamation-mark',116,24,26),
'pass':room('#d6e7ff','#8aaee0')+c(12,'wink',42,60,72)+c(9,'shock',112,62,66)+em('backhand-index-pointing-left',76,66,32,0,-1)+arr('M48 20Q78 4 102 20M92 12L104 21 90 27','#e2483a',5),
'stop':burst('#f7b733','#ffcb5c')+em('stop-sign',103,56,62)+tx('قف',103,66,30,'#fff','#a81c26')+c(1,'angry',50,58,82)+em('raised-hand',90,86,30),
'take':room('#ffd0c7','#e08d7c')+c(6,'happy',50,58,78)+em('house',108,44,50)+em('palm-up-hand',104,84,46),
'seize':'<rect width="150" height="105" fill="#1f2d4d"/><path d="M75 60L-10 0h50zM75 60L160 0h-50z" fill="#4d7bff" opacity=".45"/>'+em('oncoming-police-car',62,70,62)+em('house',114,56,42)+em('police-car-light',62,28,30)+c(4,'shock',114,92,42),
'auction':room('#ffe9b8','#b9793d')+c(2,'laugh',50,52,72)+em('megaphone',88,44,38,-8)+em('hammer',114,74,42,10)+em('house',24,86,32)+em('raising-hands',74,95,28)+em('money-bag',132,34,26),
'swap':burst('#7fd1ae','#96dcbf')+em('house',40,58,54)+em('derelict-house',110,58,54)+arr('M50 20Q75 6 98 20M88 12L100 21 86 27','#e2483a',6)+arr('M100 92Q75 104 52 92M62 100L50 91 64 85','#2b49c4',6),
'buy':room('#d9f0ff','#8cc0dd')+em('house-with-garden',108,46,56)+c(10,'think',46,56,78)+em('magnifying-glass-tilted-left',84,66,36)+em('money-bag',112,86,32),
'steal2':burst('#ff9a8b','#ffb0a4')+c(7,'love',50,58,84)+em('houses',108,60,60)+em('eyes',108,22,36),
'half':room('#fff0c2','#e0b354')+em('house',75,54,76)+'<path d="M75 8l-6 16 11 12-11 14 11 14-9 14 4 18" fill="none" stroke="#fff" stroke-width="7"/><path d="M75 8l-6 16 11 12-11 14 11 14-9 14 4 18" fill="none" stroke="#c5352a" stroke-width="3" stroke-dasharray="5 4"/>'+em('carpentry-saw',112,82,42)+c(0,'happy',24,78,46)+em('palm-up-hand',26,34,30),
'shield':sky('#bfe6f5','#d9b77e',66)+''.join(f'<rect x="{x}" y="{y}" width="17" height="9" rx="1.500" fill="{"#c08d4e" if (x+y)%2 else "#cf9f60"}" stroke="#8a5d2b" stroke-width="1"/>' for k,y in enumerate((60,69,78,87,96)) for x in range(-9 if k%2 else 0,150,18))+em('houses',75,40,44)+em('palm-tree',30,42,40)+em('palm-tree',122,42,40)+em('shield',75,76,50),
'b_fun':'<rect width="150" height="105" fill="#2b2f6e"/>'+em('ferris-wheel',58,54,76)+em('circus-tent',108,72,50)+em('fireworks',112,24,38)+em('globe-showing-asia-australia',22,84,32)+em('sparkler',22,24,26),
'b_mall':room('#ffe1ee','#c9a2b6')+em('department-store',70,46,74)+em('shopping-bags',110,78,42)+em('shopping-cart',34,86,34)+em('sparkles',122,22,24),
'b_sea':'<rect width="150" height="105" fill="#ffb27a"/><rect y="38" width="150" height="24" fill="#ffd09a"/>'+em('sun',104,34,36)+sea(56)+'<path d="M0 88h150v17H0z" fill="#e9dcc3"/><path d="M0 84h150v5H0zM8 72h4v14H8zM38 72h4v14h-4zM68 72h4v14h-4zM98 72h4v14h-4zM128 72h4v14h-4zM0 71h150v3H0z" fill="#fff"/>'+em('sailboat',72,46,40)+em('palm-tree',26,56,56)+em('palm-tree',130,58,50),
'b_fort':sky('#ffd9a8','#c9975a',80)+fort(75,88,1.15)+em('palm-tree',14,66,46)+em('palm-tree',138,68,44)+em('dove',112,14,18),
'set':burst('#5a2f8f','#6d41a3')+c(14,'laugh',75,48,72)+em('house',36,76,42)+em('house-with-garden',75,84,44)+em('house',114,76,42)+em('crown',75,13,30)+em('sparkles',24,26,24)+em('sparkles',126,26,24),
'lock':room('#dfe6ea','#94a5ad')+em('houses',75,50,70)+arr('M18 34L132 84M132 34L18 84','#7d8a91',6)+em('locked-with-key',75,64,48),
'pick':room('#e6f3d4','#8fb562')+card(36,60,-24,1)+card(54,54,-10,1,'#c5352a')+card(76,52,4,1,'#5a2f8f')+card(98,55,16,1,'#1f7a52')+card(116,63,30,1,'#c2571a')+em('eyes',75,20,38)+em('backhand-index-pointing-up',78,86,38),
'sleep':'<rect width="150" height="105" fill="#23305c"/>'+em('crescent-moon',124,22,30)+c(8,'sleep',66,62,82)+em('zzz',104,34,36)+em('brick',112,82,42)+em('star',22,22,14)+em('star',44,14,10),
'one':sky('#cdeccd','#86b86a',70)+em('turtle',62,62,68)+c(15,'sleep',112,52,46)+em('snail',118,90,30)+em('hourglass-not-done',22,26,30),
'draw2':burst('#ff9f43','#ffb468')+c(4,'happy',42,60,72)+card(94,52,-14,1.45,'#0f6a70')+card(118,58,12,1.45,'#c5352a')+tx('+2',104,98,28,'#fff','#10262b',0,'Tajawal'),
'magic':burst('#3a1f6b','#4b2c86')+em('top-hat',72,74,58)+em('rabbit-face',72,38,40)+em('magic-wand',114,52,48)+card(34,34,-20,.8,'#e2483a')+card(28,74,14,.7,'#1f8f66')+em('sparkles',108,18,28)+em('sparkles',44,12,18),
'party':burst('#ff5d8f','#ff7ba4')+c(12,'laugh',75,60,78)+em('party-popper',28,70,44)+em('party-popper',122,70,44,0,-1)+em('confetti-ball',32,22,30)+card(100,20,-12,.55,'#0f6a70')+card(116,18,2,.55,'#5a2f8f')+card(132,22,14,.55,'#1f7a52'),
'copy':room('#d5f0f2','#7dbfc5')+c(16,'happy',45,58,76)+c(16,'happy',106,58,76)+em('speech-balloon',46,14,26)+em('speech-balloon',106,14,26),
'mix':burst('#8fd3f4','#a9def7')+blend(75,72,1.12)+c(3,'shock',22,74,46)+c(8,'shock',128,74,46),
'renew':room('#dff0d0','#9dc07c')+em('wastebasket',68,64,60)+card(54,24,-22,.8,'#c5352a')+card(72,18,6,.8,'#2b49c4')+card(90,26,26,.8,'#c2571a')+em('broom',114,62,56),
'hold':room('#ffe7c2','#d0a065')+em('balance-scale',75,60,64)+c(2,'calm',30,48,50)+c(13,'calm',120,48,50)+card(66,20,-10,.6)+card(84,20,10,.6),
'trade':burst('#ffb0c8','#ffc3d6')+c(10,'wink',34,66,60)+c(4,'happy',116,66,60)+card(66,34,-14,.8)+card(78,32,0,.8,'#c5352a')+card(90,34,14,.8,'#5a2f8f')+arr('M58 66H92M84 58L94 66 84 74','#e2483a',5)+arr('M92 88H58M66 80L56 88 66 96','#2b49c4',5),
'grab':'<rect width="150" height="105" fill="#26343f"/><path d="M75 0L20 105H130z" fill="#ffe9a8" opacity=".25"/>'+card(48,66,-20,1.150)+card(68,60,-5,1.150)+card(98,42,14,1.150,'#c5352a')+em('pinching-hand',112,34,46)+em('raccoon',28,32,40),
'peek':burst('#ffdf80','#ffe9a6')+c(1,'think',48,60,78)+card(94,62,-14,1.050,'#c5352a')+card(110,60,4,1.050,'#1f7a52')+card(126,64,20,1.050,'#5a2f8f')+em('magnifying-glass-tilted-left',100,42,52),
'nodraw':burst('#f0683c','#f68260')+c(17,'smug',50,56,82)+em('flexed-biceps',102,34,42)+card(104,78,-8,1,'#0f6a70')+card(109,78,4,1,'#0f6a70')+em('prohibited',108,78,46),
'back':room('#d8e4ff','#93a9dd')+em('bank',38,56,54)+card(108,52,12,1.400,'#1f7a52')+arr('M64 26Q86 8 104 22M92 14L106 24 92 30','#e2483a',6)+em('palm-up-hand',108,90,44),
'joker':burst('#5a2f8f','#7446ad')+c(20,'laugh',75,56,92)+em('sparkles',22,28,26)+em('sparkles',128,30,26)+card(22,78,-18,.8,'#e2483a')+card(128,78,18,.8,'#1f8f66'),
'getj':burst('#2f8f7a','#44a48f')+c(20,'shock',98,58,74)+em('magnet',44,50,56,90)+arr('M66 40H76M66 52H78M66 64H76','#ffc928',3)+c(2,'laugh',20,86,40),
'rentany':burst('#17877e','#2a9d93')+em('house-with-garden',52,54,62)+em('key',100,46,48)+em('money-bag',104,82,38)+em('coin',26,20,24)+em('coin',128,22,24),
'qatif':sky('#ffdca6','#cf9f63',78)+mud(26,86,1.150,'#c9945a')+mud(122,86,1.150,'#c9945a')+fort(75,90,.95)+em('palm-tree',52,78,34)+em('palm-tree',100,78,34),
'safwa':sky('#c3e8f7','#8dbb64',52)+em('palm-tree',28,42,58)+em('palm-tree',122,42,58)+em('palm-tree',58,34,34)+'<ellipse cx="75" cy="80" rx="58" ry="21" fill="#c9a06a"/><ellipse cx="75" cy="78" rx="51" ry="17" fill="#1f8fc4"/><g fill="none" stroke="#bfeaff" stroke-width="2"><ellipse cx="75" cy="78" rx="13" ry="4"/><ellipse cx="75" cy="78" rx="27" ry="8.500"/><ellipse cx="75" cy="78" rx="41" ry="13"/></g>'+em('droplet',75,56,26)+em('duck',104,74,22),
'tarout':'<rect width="150" height="105" fill="#ffc7a8"/>'+em('sun',126,24,26)+'<path d="M8 88Q75 34 142 88z" fill="#b5854b"/>'+fort(75,68,.78)+sea(82)+em('sailboat',26,72,30)+em('palm-tree',118,64,32),
'kuwaikib':room('#ffeebc','#c89a55')+shop(38,82,1.050)+shop(112,82,1.050)+em('basket',75,82,36)+em('tangerine',66,68,16)+em('red-apple',78,66,16)+em('fish',38,72,20)+em('sheaf-of-rice',112,70,22),
'awamiya':sky('#cfeeff','#7fae45',58)+mud(36,64,.950)+mud(114,64,.950)+em('sheaf-of-rice',26,84,36)+em('sheaf-of-rice',52,90,34)+em('tractor',92,82,44)+em('palm-tree',75,42,46)+em('sheaf-of-rice',130,88,34),
'toubi':sky('#e2dcff','#79a84e',58)+em('deciduous-tree',34,48,56)+em('deciduous-tree',116,48,56)+em('palm-tree',75,40,52)+em('basket',75,84,40)+em('tangerine',64,72,17)+em('tangerine',78,68,17)+em('lemon',88,75,17)+em('tangerine',34,42,11)+em('tangerine',44,52,11)+em('tangerine',112,42,11)+em('tangerine',122,54,11),
'sihat':'<rect width="150" height="105" fill="#ffd3e2"/>'+em('sun-with-face',28,24,28)+em('cityscape',112,42,50)+sea(60,'#3aa6c9','#2286aa')+em('speedboat',58,56,44)+em('fish',36,90,26)+em('tropical-fish',74,92,24)+em('umbrella-on-ground',120,82,38),
'qudaih':sky('#ffd9ad','#cf9a5f',72)+mud(32,84,1.200,'#d39d62')+mud(75,78,1.350,'#c98d50')+mud(118,84,1.200,'#d39d62')+em('amphora',52,90,28)+em('amphora',98,90,28)+em('red-paper-lantern',75,16,1),
'jish':sky('#c9e6ff','#8fbf5a',56)+em('cow',98,76,42)+em('goat',56,82,32)+mud(34,74,.95)+em('evergreen-tree',122,46,40)+em('palm-tree',75,40,44)+em('sunflower',22,90,24)+em('sunflower',132,92,24),
'umm':sky('#ffe6c7','#b98a52',70)+mud(75,86,1.500,'#d8aa70')+em('dove',30,34,42)+em('dove',116,28,42,0,-1)+em('dove',75,18,28)+em('palm-tree',22,74,44)+em('palm-tree',130,74,44),
'khuwail':sky('#bcd7e6','#7da24d',56)+em('palm-tree',24,46,58)+em('palm-tree',126,46,58)+em('palm-tree',104,40,38)+em('palm-tree',48,40,38)+'<path d="M50 66h50v24q-25 9-50 0z" fill="#9b8a78"/><ellipse cx="75" cy="66" rx="25" ry="7.500" fill="#c4b4a1"/><ellipse cx="75" cy="66" rx="19" ry="5" fill="#1c5f7d"/><path d="M54 66V32M96 66V32M50 32h50" stroke="#6b3f1f" stroke-width="4" stroke-linecap="round"/><path d="M75 32v14" stroke="#d9b98a" stroke-width="2"/>'+em('bucket',75,56,24),
'awjam':sky('#ffe2a8','#dcae6a',60)+em('sun',122,22,30)+em('two-hump-camel',52,66,1)+em('camel',62,64,62)+em('palm-tree',114,58,52)+em('cactus',24,84,28)+em('tent',116,88,34),
}
MON={1:('#cfe8c9',[('coin',75,56,58)]),2:('#ffd0df',[('coin',54,60,50),('coin',96,60,50)]),3:('#ffd9b0',[('coin',75,38,42),('coin',50,72,42),('coin',100,72,42)]),4:('#cfe0fb',[('dollar-banknote',75,58,84)]),5:('#ded0f5',[('dollar-banknote',62,48,70),('dollar-banknote',88,68,70)]),10:('#ffc4bd',[('money-bag',75,56,88),('coin',28,84,28),('coin',122,84,28)])}
for v,(bg,L) in MON.items():
    import colorsys;A[f'm{v}']=burst(bg,'#ffffff55')+''.join(em(*l) for l in L)
A={k:v.replace(em('red-paper-lantern',75,16,1),'').replace(em('two-hump-camel',52,66,1),'') for k,v in A.items()}
PACK=os.environ.get('PACK','orig')
def tower(x,y,w,h,col,win='#ffe9a0',top=''):
    W=''.join(f'<rect x="{x-w/2+3+i*((w-6)/3):.1f}" y="{y-h+6+j*8}" width="{(w-6)/3-1.5:.1f}" height="4.500" rx=".8" fill="{win}" opacity="{.95 if (i+j)%3 else .4}"/>' for i in range(3) for j in range(int((h-8)/8)))
    return f'<rect x="{x-w/2}" y="{y-h}" width="{w}" height="{h}" rx="2" fill="{col}"/><rect x="{x+w*.2}" y="{y-h}" width="{w*.3}" height="{h}" rx="2" fill="#000" opacity=".14"/>{W}{top}'
def hills(y,a,b,peak=0):
    P=lambda y,c,k:f'<path d="M-10 {y+30}L{18+k} {y-16}L{44+k} {y+8}L{74+k} {y-26}L{106+k} {y+6}L{132+k} {y-14}L165 {y+30}z" fill="{c}" stroke="{c}" stroke-width="6" stroke-linejoin="round"/>'
    return P(y-6,a,6)+P(y+6,b,-8)
def stone(x,y,s=1,a='#f3efe6',b='#c5503a'):return f'<g transform="translate({x} {y}) scale({s})"><path d="M-17 0l2-44h30l2 44z" fill="{a}"/>'+''.join(f'<rect x="-16.500" y="{-40+i*10}" width="33" height="3.500" fill="{[b,"#2f7fb8","#e3a62f","#3f8f5a"][i]}"/>' for i in range(4))+'<path d="M-15-44v-5h7v5m4 0v-5h8v5m4 0v-5h7v5z" fill="#f3efe6"/><rect x="-5" y="-13" width="10" height="13" rx="1.500" fill="#7a3f22"/><rect x="-10" y="-32" width="6" height="6" fill="#33415c"/><rect x="4" y="-32" width="6" height="6" fill="#33415c"/></g>'
def oldj(x,y,s=1,c='#fff3de'):return f'<g transform="translate({x} {y}) scale({s})"><rect x="-17" y="-52" width="34" height="52" fill="{c}"/>'+''.join(f'<rect x="{a}" y="{b}" width="11" height="13" rx="1.500" fill="{k}"/><path d="M{a+2} {b+2}v9M{a+5.500} {b+2}v9M{a+9} {b+2}v9" stroke="#fff" stroke-width=".9" opacity=".7"/>' for a,b,k in((-14,-47,'#8a5a2c'),(3,-47,'#2f8f8a'),(-14,-30,'#2f8f8a'),(3,-30,'#8a5a2c')))+'<path d="M-6 0v-10a6 6 0 0 1 12 0V0z" fill="#8a5a2c"/><path d="M-19-52h38v-4h-38z" fill="#d9b98a"/></g>'
def tentw(x,y,s=1):return f'<g transform="translate({x} {y}) scale({s})"><path d="M-22 0v-14L0-32 22-14V0z" fill="#fff"/><path d="M0-32L22-14V0H6z" fill="#dfe8ee"/><path d="M-6 0l6-16L6 0z" fill="#8fa4b2"/></g>'
if PACK=='orig':
    A.update({
    'b_sea':sky('#cfe8ff','#c9a56b',80)+tower(75,90,62,74,'#e2725b')+'<rect x="52" y="8" width="46" height="13" rx="3" fill="#7a1f2b"/>'+''.join(em('star',x,14.5,10) for x in(59,67,75,83,91))+'<path d="M58 90V74h34v16z" fill="#7a1f2b"/><path d="M54 74h42l-4-7H58z" fill="#ffd45c"/>'+em('palm-tree',22,70,50)+em('palm-tree',128,70,50)+em('bellhop-bell',112,92,26),
    'b_fort':'<rect width="150" height="105" fill="#2c3568"/><rect y="60" width="150" height="45" fill="#4a4f93"/>'+tower(28,105,26,46,'#3f7fc2')+tower(122,105,28,54,'#7a57b8')+tower(52,105,20,62,'#d2694c')+tower(99,105,18,58,'#2f9a8a')+tower(75,105,24,92,'#16a0c8','#fff3c0','<path d="M63 13L75-2 87 13z" fill="#0d7fa0"/>')+em('cloud',34,24,34)+em('cloud',120,30,38),
    'qatif':sky('#ffd9a8','#d8a765',84)+tower(24,90,18,40,'#6f86b8')+tower(128,90,20,46,'#8a77b5')+'<path d="M38 90L42 14q8-10 16 0l4 76z" fill="#3f8fc0"/><path d="M43.500 32L45 16q5-6 10 0l1.500 16q-6.500 9-13 0z" fill="#ffd9a8"/><path d="M50 90V38l6-6 6 58z" fill="#000" opacity=".12"/><path d="M88 90L98 18l10 72z" fill="#c9893f"/><circle cx="98" cy="38" r="6.500" fill="#ffd45c"/><path d="M98 18V6" stroke="#c9893f" stroke-width="2"/>'+mud(75,94,.62,'#c9945a')+em('palm-tree',14,84,34)+em('palm-tree',138,84,34),
    'safwa':'<rect width="150" height="105" fill="#ffcfa3"/>'+em('sun',118,22,26)+hills(54,'#a8644a','#8a4a3a')+'<path d="M0 74q50-9 150 0v31H0z" fill="#e0a566"/>'+em('camel',52,74,50)+em('palm-tree',22,66,44)+em('teapot',104,84,32)+em('hot-beverage',126,88,22),
    'tarout':'<rect width="150" height="105" fill="#bfe9f7"/>'+em('sun',24,22,26)+sea(60,'#2397bd','#1675a0')+'<path d="M84 64h42l-4-8H88z" fill="#8a929a"/><path d="M96 56l9-42 9 42M99 42h12M101.500 30h7M97 50l14-9M100 40l9-10" fill="none" stroke="#c5352a" stroke-width="2.600"/><path d="M90 64v16M120 64v16" stroke="#6b737b" stroke-width="4"/>'+em('ship',42,60,44)+em('oil-drum',74,88,28)+em('fish',118,92,24)+em('palm-tree',10,68,34),
    'kuwaikib':sky('#fff0b8','#d9b25c',64)+em('palm-tree',28,46,58)+em('palm-tree',122,46,58)+em('palm-tree',75,38,46)+em('basket',75,82,44)+'<g fill="#7a3216"><circle cx="66" cy="70" r="5"/><circle cx="75" cy="67" r="5.500" fill="#a34a1c"/><circle cx="84" cy="70" r="5"/><circle cx="71" cy="74" r="4.500" fill="#c8702a"/><circle cx="80" cy="75" r="4.500"/></g>'+em('sheaf-of-rice',34,86,30)+em('tomato',116,88,26),
    'awamiya':'<rect width="150" height="105" fill="#cfe9f5"/>'+hills(48,'#b08a64','#94704e')+'<path d="M0 66q75-8 150 0v39H0z" fill="#e3c795"/>'+''.join(tentw(x,y,z) for x,y,z in((20,78,.6),(48,75,.55),(76,74,.55),(104,75,.55),(130,78,.6),(34,95,.85),(75,96,.95),(116,95,.85)))+em('dove',26,20,24)+em('dove',112,16,20,0,-1),
    'toubi':'<rect width="150" height="105" fill="#ffd7c2"/>'+sea(76,'#2aa3bd','#1a7f9d')+oldj(26,80,1.05,'#fff3de')+oldj(62,80,1.2,'#ffe4c9')+'<path d="M112 78q-3-44 0-66 3 22 0 66z" fill="#fff" stroke="#fff" stroke-width="5"/><path d="M112 16q-10 14-9 34M112 16q10 14 9 34" stroke="#dff3fb" stroke-width="4" fill="none" stroke-linecap="round"/>'+em('sailboat',132,76,28)+em('tropical-fish',84,94,22),
    'sihat':'<rect width="150" height="105" fill="#ffe0c9"/>'+em('sun',122,22,26)+hills(56,'#c0785a','#a35d45')+'<path d="M0 76q75-9 150 0v29H0z" fill="#8fb35c"/>'+em('palm-tree',24,64,52)+em('palm-tree',52,60,44)+em('palm-tree',126,64,52)+em('palm-tree',98,60,44)+em('basket',75,86,34)+em('dove',60,22,26),
    'qudaih':'<rect width="150" height="105" fill="#d6eefb"/>'+hills(46,'#5f9a5c','#427a45')+'<path d="M0 70q75-10 150 0v35H0z" fill="#79b04e"/>'+em('cloud',28,22,36)+em('cloud',122,16,30)+stone(34,96,1.05)+stone(75,92,1.2,'#f3e6d2','#2f7fb8')+stone(116,96,1.05)+em('mountain-cableway',76,20,1),
    'jish':'<rect width="150" height="105" fill="#ffe3ec"/>'+hills(48,'#8d86b5','#6f689c')+'<path d="M0 70q75-9 150 0v35H0z" fill="#7fae57"/>'+em('rose',28,76,46)+em('rose',75,80,54)+em('rose',122,76,46)+em('grapes',50,92,24)+em('honey-pot',101,92,24)+em('cloud',118,18,30),
    'umm':'<rect width="150" height="105" fill="#cfe4ff"/>'+em('snow-capped-mountain',46,46,74)+em('snow-capped-mountain',108,48,66)+'<path d="M0 72q75-9 150 0v33H0z" fill="#eef5fb"/>'+em('snowflake',20,18,20)+em('snowflake',78,14,18)+em('snowflake',134,20,20)+tower(75,98,14,40,'#7fd1e6','#fff')+em('evergreen-tree',26,84,34)+em('evergreen-tree',122,84,34),
    'khuwail':'<rect width="150" height="105" fill="#c9f0ee"/>'+em('sun',126,20,26)+sea(58,'#23a99a','#14857c')+em('desert-island',52,54,72)+em('sailboat',116,58,36)+em('mango',28,90,28)+em('mango',50,94,24)+em('tropical-fish',94,90,26)+em('fish',126,90,24),
    'awjam':'<rect width="150" height="105" fill="#d3ecd9"/>'+hills(48,'#6f9d78','#4f7f5b')+'<path d="M0 70q75-9 150 0v35H0z" fill="#5e9448"/>'+'<path d="M64 88l4-58h14l4 58z" fill="#8d8478"/><path d="M66 30h18v-7H66z" fill="#6f675c"/><rect x="71" y="42" width="8" height="9" fill="#3a352e"/><path d="M65 72h20M66 58h18" stroke="#6f675c" stroke-width="2"/>'+em('evergreen-tree',22,64,52)+em('evergreen-tree',46,72,42)+em('evergreen-tree',128,64,52)+em('evergreen-tree',104,72,42)+em('monkey',36,92,28)+em('honey-pot',112,92,26),
    })
    A['qudaih']=A['qudaih'].replace(em('mountain-cableway',76,20,1),'')
A['key']='<circle cx="75" cy="52" r="46" fill="#fff"/>'+em('key',75,52,62)
if __name__=='__main__':
    chars=open('chars.js').read();only=sys.argv[1:] or list(A);out={};pr={}
    with sync_playwright() as p:
        b=p.chromium.launch();g=b.new_page(viewport={'width':450,'height':315},device_scale_factor=2)
        g.set_content(f'<!DOCTYPE html><style>{open("../fonts.css").read()}body{{margin:0}}#r{{width:450px;height:315px;display:block}}</style><b style="font-family:Lalezar;position:absolute;opacity:0">ا</b><b style="font-family:Tajawal;font-weight:900;position:absolute;opacity:0">2</b><div id=x></div>');g.evaluate('document.fonts.ready')
        g.evaluate("()=>{const f=(e)=>e;window.enc=(im,w,h,q,t)=>new Promise(r=>{const i=new Image;i.onload=()=>{const c=document.createElement('canvas');c.width=w;c.height=h;const x=c.getContext('2d');x.imageSmoothingQuality='high';x.drawImage(i,0,0,w,h);r(c.toDataURL(t,q))};i.src=im})}")
        for k in only:
            s=re.sub(r'@@(\d+)\|(\w+)@@',lambda m:g.evaluate('([i,e])=>CH(L[i],e).replace("<svg ","<svg width=100 height=100 ")',[int(m[1]),m[2]]),A[k])
            g.evaluate('s=>{document.getElementById("x").innerHTML=s}',f'<svg id=r viewBox="0 0 150 105">{s}</svg>');g.wait_for_timeout(120)
            png='data:image/png;base64,'+base64.b64encode(g.locator('#r').screenshot(omit_background=True)).decode()
            out[k]=g.evaluate("p=>enc(p,480,336,.8,'image/webp')",png);pr[k]=g.evaluate("p=>enc(p,900,630,.86,'image/jpeg')".replace('jpeg','png' if k=='key' else 'jpeg'),png)
        if not sys.argv[1:]:
            open('art.js','w').write('const IMG='+json.dumps(out)+';\n');open('art-print.js','w').write('const IMG='+json.dumps(pr)+';\n')
        g.set_viewport_size({'width':1500,'height':1100});g.set_content('<body style="margin:0;display:flex;flex-wrap:wrap;gap:4px;font:14px sans-serif">'+''.join(f'<div><img width=208 src="{v}"><br>{k}</div>' for k,v in out.items()));g.wait_for_timeout(400);g.screenshot(path='a.png',full_page=True)
        print(sum(map(len,out.values()))//1024,'KB',len(out))

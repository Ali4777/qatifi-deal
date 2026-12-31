# يجمع طبقات الشخصيات في صور قليلة، ويسوي المصغرات
import sys,os;sys.path.insert(0,'../r3')
from PIL import Image,ImageEnhance
sys.argv=['x','.']
import sheet as S
D='../r3/avf';S.sys.argv=['x',D];S.D=D;Z=340
EX=['calm','happy','smug','angry','shock','sad','think','wink','laugh','sleep'];os.makedirs('av',exist_ok=True);tot=0
def E(im,c=1.14,b=1.10):a=im.getchannel('A');r=ImageEnhance.Color(ImageEnhance.Brightness(im.convert('RGB')).enhance(b)).enhance(c).convert('RGBA');r.putalpha(a);return r
def rd(n,c=1.14,b=1.10):return E(Image.open(f'{D}/{n}.png').convert('RGBA'),c,b)
def grid(name,rows,q=80):
    global tot
    im=Image.new('RGBA',(Z*max(map(len,rows)),Z*len(rows)))
    for y,r in enumerate(rows):
        for x,t in enumerate(r):im.paste(t,(x*Z,y*Z))
    im.save(f'av/{name}.webp','WEBP',quality=q,method=6,alpha_quality=88);tot+=os.path.getsize(f'av/{name}.webp')
for g in'mf':
    grid('w-'+g,[[rd(f'brow-{g}-{e}',1,1.05) for e in EX]])
    for i in range(10):k=lambda e:0 if e in('laugh','sleep') else i;grid(f'b-{g}{i}',[[rd(f'{g}{k(e)}-{e}-s',1.32,1.13) for e in EX],[rd(f'{g}{k(e)}-{e}-e') for e in EX]])
for i in range(4):grid(f'bd{i}',[[rd(f'beard-{i}-{e}',1,1.05) for e in EX]])
for i in range(7):grid(f'gl{i}',[[rd(f'gl-{i}')]],84)
for i in range(20):grid(f'hr{i}',[[rd(f'hair-{i}',1,1.05),rd(f'hair-{i}u',1,1.05)]],82)
for i in range(36):grid(f'ht{i}',[[rd(f'hat-{i}',1.28,1.08)]],84)
for i in range(30):grid(f'ft{i}',[[rd(f'fit-{i}',1.28,1.08)]],84)
print('KB',tot//1024,len(os.listdir('av')))
# المصغرات من الملفات النهائية نفسها
def L(n):
    k=lambda f,x=0,y=0:Image.open(f'av/{f}.webp').convert('RGBA').crop((x*Z,y*Z,x*Z+Z,y*Z+Z))
    return k(*n) if isinstance(n,tuple) else k(n)
FULL={0,1,2,3,4,11,12,13,14,34};KEEP={26,28,29,35};HC='#3a2217';SK='#d99c70'
def comp(g='m',ey=0,hr=None,ht=None,gl=None,ft=14,bd=None):
    c=S.tint(L((f'b-{g}{ey}',0,0)),SK,S.hexc('#f8dcc8'));A=c.alpha_composite;T=lambda n:S.tint(L(n),HC,S.hexc('#c4c4c4'));A(L(f'ft{ft}'));A(L((f'b-{g}{ey}',0,1)));A(T((f'w-{g}',0,0)))
    if bd is not None:A(T((f'bd{bd}',0,0)))
    if gl is not None:A(L(f'gl{gl}'))
    if hr is not None and ht not in FULL:A(T((f'hr{hr}',1 if ht is not None and ht not in KEEP else 0,0)))
    if ht is not None:A(L(f'ht{ht}'))
    return c
GH={12,13,14,15,16,17,18,19};A=[]
for i in range(36):A.append(comp('f' if i in(11,12,13,14) else 'm',ht=i,hr=2).crop((30,0,310,280)))
for i in range(20):A.append(comp('f' if i in GH else 'm',hr=i).crop((30,0,310,280)))
for i in range(7):A.append(comp(gl=i,hr=2).crop((80,60,260,240)))
for i in range(10):A.append(comp(ey=i,hr=2).crop((90,70,250,230)))
for i in range(30):A.append(comp(ft=i,hr=2).crop((50,100,290,340)))
for i in range(4):A.append(comp(bd=i,hr=2).crop((70,80,270,280)))
t=Image.new('RGB',(12*110,9*110),(214,232,222))
for i,a in enumerate(A):b=Image.new('RGBA',a.size,(214,232,222,255));b.alpha_composite(a);t.paste(b.convert('RGB').resize((110,110),Image.LANCZOS),(i%12*110,i//12*110))
t.save('av/thumbs.webp','WEBP',quality=82,method=6);print('thumbs KB',os.path.getsize('av/thumbs.webp')//1024);t.save('/tmp/thumbs.png')

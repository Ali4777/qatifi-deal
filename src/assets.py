import glob,base64,io,os,sys
from PIL import Image,ImageEnhance
R='/home/claude/qd/r3/';o=[];tot=0
def add(sel,im,q,w):
    global tot
    if im.width>w:im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS)
    b=io.BytesIO();im.save(b,'WEBP',quality=q,method=6,alpha_quality=90);s=base64.b64encode(b.getvalue()).decode();tot+=len(s);o.append(f'{sel}{{background-image:url(data:image/webp;base64,{s})}}')
E=['calm','happy','laugh','smug','angry','shock','sad','sleep','think','wink','cool'];miss=0
for i in range(19):
    for e in E:
        f=f'{R}out/{i}-{e}.png'
        if not os.path.exists(f):
            miss+=1;L=sorted(glob.glob(f'{R}out/{i}-*.png')) or sorted(glob.glob(f'{R}t1/{i}-*.png'));f=L[0]
        im=ImageEnhance.Color(ImageEnhance.Brightness(Image.open(f).convert('RGBA')).enhance(1.10)).enhance(1.14);add(f'.f-{i}-{e}',im,80,300)
def crop(f):im=Image.open(f);return im.crop(im.getbbox())
p=lambda a,b:R+(a if os.path.exists(R+a) else b)
add('.felt',crop(p('fl.png','tl.png')),84,1900);add('.felt.p',crop(p('fp.png','tp.png')),84,1200);add('#bank button',crop(R+'props/tray.png'),85,600);add('.bk i',crop(R+'props/money.png'),88,160)
os.makedirs('stages',exist_ok=True);inl=[];web=[]
def st(sel,im,name,q,w):
    if not os.path.exists('stages/'+name) or '-f' in sys.argv:
        if im.width>w:im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS)
        im.save('stages/'+name,'WEBP',quality=q,method=6,alpha_quality=88)
    d=open('stages/'+name,'rb').read();inl.append(f'{sel}{{background-image:url(data:image/webp;base64,{base64.b64encode(d).decode()})}}');web.append(f'{sel}{{background-image:url(stages/{name})}}')
st('.stage[data-s=maj] .room',Image.open(R+'fr.png').convert('RGB'),'maj.webp',80,1800)
for k in('sea','camp','farm','city'):
    if not os.path.exists(R+f'st-{k}-p.png'):print('no',k);continue
    a=Image.open(R+f'st-{k}-r.png').convert('RGBA');st(f'.stage[data-s={k}] .room',a,k+'.webp',80,1800)
    st(f'body[data-s={k}] .felt',crop(R+f'st-{k}-l.png'),k+'-l.webp',80,1700);st(f'body[data-s={k}] .felt.p',crop(R+f'st-{k}-p.png'),k+'-p.webp',80,1000)
TH=[]
for k in('maj','sea','camp','farm','city'):
    f=f'stages/{k}-t.webp'
    if os.path.exists(f):TH.append(k);b=base64.b64encode(open(f,'rb').read()).decode();x=f'button[data-s={k}] .th{{background-image:url(data:image/webp;base64,{b})}}';inl.append(x);web.append(x)
print('thumbs',TH);open('stages-inline.css','w').write('\n'.join(inl)+'\n');open('stages-web.css','w').write('\n'.join(web)+'\n')
open('assets.css','w').write('\n'.join(o)+'\n');print('missing',miss,'KB',tot//1024)

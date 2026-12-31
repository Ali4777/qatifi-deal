# طبقات الشخصية القابلة للتصميم: v/bin/python av.py out px spp job...
#  base:<m|f>:<eye>  brow:<m|f>  beard:<k>  hair:<k>  hat:<k>  gl:<k>  fit:<k>
from ch3 import *
RND=np.random.RandomState
def T(p,*a):return [p[i]-a[i] for i in range(3)]
def chain(p,L,k=.05):
    d=np.full_like(p[0],9.)
    for (a,ra),(b,rb) in zip(L,L[1:]):d=smin(d,cap(p,a,b,ra,rb),k)
    return d
def bez(a,b,c,r0,r1,n=12):
    a,b,c=map(np.array,(a,b,c));return [(tuple((1-t)**2*a+2*t*(1-t)*b+t*t*c),r0+(r1-r0)*t) for t in np.linspace(0,1,n)]
# ---------- العيون ----------
EYES=[dict(iris='#5a3015'),dict(iris='#120c0a',uo=5,lo=2,ir=1.22),dict(iris='#b8731e',tl=-9,uo=-2),dict(iris='#3f8a3a',tl=-7,lash=1),dict(iris='#2f7fd0',uo=4,ir=1.1),
 dict(iris='#8d9aa6',uo=-13,lo=-3),dict(iris='#7a5a22',kohl=1,lash=1,uo=1),dict(iris='#c9d422',slit=1,tl=-13,uo=-3),dict(iris='#9a4fe0',uo=9,lo=5,ir=1.42),dict(iris='#b3261c',tl=-19,uo=-6,lo=-3)]
OPEN=['calm','happy','smug','angry','shock','sad','think','wink','laugh','sleep']
class Av(Ch):
    def __init__(s,g='m',ey=0):
        E0=EYES[ey];s.E=E0;s.g=g;super().__init__(dict(f=1 if g=='f' else 0,sk='#f6d7c0',w=.98 if g=='m' else 1,nose=.98 if g=='m' else .95,iris=E0['iris'],lip='#c2524e',hc='#cfcfcf',eye='#1a0d0a' if E0.get('kohl') else '#6b3a34'))
    def ex(s,k):
        e=dict(EX[k]);E0=s.E
        if e['uo']>0 and k!='sleep':
            e['uo']=max(5,e['uo']+E0.get('uo',0));e['lo']=max(5,e['lo']+E0.get('lo',0));e['tl']=e.get('tl',0)+E0.get('tl',0);e['ir']=e.get('ir',1)*E0.get('ir',1)
        return e
    def mats(s):
        o=s.o;M=s.M={};M['skin']=mat('skin',vc=True,rough=.44,sss=.35,bump=.04,bscale=38);M['hair']=mat('hair','#c4c4c4',.55,sheen=.3);M['sclera']=mat('sc','#f7f3ee',.12,coat=1,sss=.1);M['iris']=mat('ir',o['iris'],.2,coat=1);M['ring']=mat('rg','#1c0d06',.2,coat=1);M['pupil']=mat('pu','#030202',.08,coat=1);M['black']=mat('bk','#0b0706',.4);M['teeth']=mat('te','#fbf8f0',.22,coat=.5,sss=.1);M['tongue']=mat('to','#c04a50',.35,sss=.3)
        M['gold']=mat('go','#e9b13b',.25,metal=1);M['dark']=mat('dk','#07090c',.06,coat=1);M['lens']=mat('ln','#ffffff',.02,tr=1);M['lens'].node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=.10;M['frame']=mat('fr','#15120f',.3,coat=.6);M['cloth']=mat('cl','#cccccc',.82,sheen=.35,bump=.12,bscale=150)
    def eyes(s,e):
        super().eyes(e)
        if s.E.get('slit'):
            for o in bpy.data.objects:
                if o.type=='MESH' and len(o.data.materials)==4 and o.data.materials[0]==s.M['sclera']:
                    for q in o.data.polygons:
                        c=q.center.normalized()
                        if c.z>.9:q.material_index=2 if (c.x/.075)**2+(c.y/.40)**2<1 else 1 if c.z>.885 else 3
        if s.E.get('lash') and not s.f and e['uo']>0:
            for sd in(-1,1):
                if not(e.get('wk') and sd>0):s.lash(e,sd)
HE=lambda p:Av('m').head(p,EX['calm'])
# ---------- الشعر ----------
def sdf_scalp(p,hl=.66,Tf=None,stf=None,low=.50,ears=1):
    x,y,z=p;ax=np.abs(x);d=HE(p);h=hl-.10*(ax/.6)**2;front=ss(h-.03,h+.05,z+.55*ss(-.75,-.15,y)*(1+.25*(z<.3)));m=front*ss(-.62,-.35,z+.35*ss(.2,.8,y))*ss(-.42,-.22,y);m=np.maximum(m,ss(h,h+.06,z))
    if ears:m=m*ss(-.02,.05,ell((ax,y,z),(.93,.05,-.03),(.14,.22,.30)))
    t=Tf(x,y,z)if Tf else .10+.20*ss(.55,1.,z);st=stf(x,y,z) if stf else .018*np.sin(x*24+4*np.sin(y*3+z*2))+.010*np.sin(x*52+y*9)
    return np.where((y<-.30)&(z<.25),9,d-t*m+.02-st*m)
def sdf_long(p,bot=-1.75,wave=0,bang=0,part=.18,fl=.10):
    x,y,z=p;ax=np.abs(x);xw=x+wave*np.sin(z*5.5+np.sign(x)*.6)*ss(.3,-.4,z);d=ell(p,(0,.12,.24),(1.,1.04,1.03));dr=(np.hypot(xw/(1.+fl*ss(0,bot+.35,z)+wave*.6*ss(.2,-.5,z)),(y-.22)/.86)-1)*.95;d=np.where(z>.2,d,np.maximum(dr,bot+.08*np.sin(x*5)-z));d=smin(d,dr+9*(z>.2)+np.maximum(bot-z,0),.05)
    an=np.arctan2(xw-part,np.where(z>.2,y+.1,y));st=.028*np.sin(an*17+1.2*np.sin(z*2.6))+.014*np.sin(an*39+z*2);d=d-st
    if bang:op=np.maximum(np.maximum(z-(.46+.05*np.cos(x*9)),ax-.79),y+.12)
    else:op=np.maximum(np.maximum(z-(.70-.62*np.abs(x-part)**1.5),ax-.80),y+.12)
    op=np.maximum(op,-2.2-z);d=d+.03*np.exp(-((x-part)/.02)**2)*(z>.7)*(not bang);return smax(d,-op,.05)
def slick(p,k=1):return sdf_scalp(p,.70,lambda x,y,z:.07+.05*ss(.6,1.,z),lambda x,y,z:k*.012*np.sin(x*44+np.sin(y*4)))
def tails(p,L,st=.02,f=22):
    d=chain(p,L);x,y,z=p;return d-st*np.sin(x*f+z*3+np.sin(z*4))
def spikes(p,pts,r0=.17,r1=.02):
    d=np.full_like(p[0],9.)
    for a,b in pts:d=smin(d,cap(p,a,b,r0,r1),.04)
    return d
def braid(p,P,r):
    d=np.full_like(p[0],9.)
    for i,c in enumerate(P):
        o=.05*(1 if i%2 else -1);d=smin(d,ell(p,(c[0]+o,c[1],c[2]),(r*1.05,r,r*.85)),.03)
    return d
def H_dread(p):
    r=RND(3);d=sdf_scalp(p,.68,lambda x,y,z:.10+0*x);
    for i in range(46):
        a=(i/46)*2*np.pi
        if abs(((a+np.pi)%(2*np.pi))-np.pi)<.62:continue   # الوجه مفتوح
        sx,sy=math.sin(a),-math.cos(a);L=r.uniform(-.95,-.35);d=smin(d,chain(p,[((sx*.62,.1+sy*.62,.98),.085),((sx*1.0,.1+sy*1.02,.55),.085),((sx*1.09,.12+sy*1.05,.0),.08),((sx*1.10,.12+sy*1.05,L),.06)],.03),.02)
    for i in range(9):
        x=-.55+i*.1375;d=smin(d,chain(p,[((x*.8,-.2,1.15),.085),((x*1.05,-.80,.98-abs(x)*.2),.08),((x*1.25,-.98,.66),.055)],.03),.02)
    return d+.008*np.sin(p[2]*60)
def H_messy(p):
    r=RND(8);d=sdf_scalp(p,.62,lambda x,y,z:.12+.18*ss(.5,1.,z)+.03*np.sin(x*9+y*7))
    for i in range(13):
        x=-.72+i*.12;d=smin(d,chain(p,[((x*.75,-.45,1.10),.15),((x*.98+r.uniform(-.05,.05),-.93+abs(x)*.25,.82),.12),((x*1.08+r.uniform(-.08,.08),-1.02+abs(x)*.42,.50+r.uniform(-.06,.05)),.03)],.04),.035)
    return d-.012*np.sin(p[0]*40+p[2]*6)
def H_curls(p,big,lo,res):
    q=[];Ch.curls.__globals__;r=RND(4)
    d=np.full_like(p[0],9.)
    for i in range(420 if big else 260):
        u=r.uniform(-1,1);t=r.uniform(0,2*np.pi);R=math.sqrt(1-u*u);v=np.array([R*math.cos(t),R*math.sin(t),u])
        if big:
            c=np.array([0,.14,.20])+v*np.array([1.22,1.12,1.22])*r.uniform(.9,1.04)
            if c[2]<-.85 or (c[1]<-.30 and c[2]<.62-.15*abs(c[0]) and abs(c[0])<.92) or (c[1]<-.55 and c[2]<.3):continue
        else:
            c=np.array([0,.08,.30])+v*np.array([.93,.98,.97])*r.uniform(.97,1.05)
            if (c[2]<.05 and c[1]<.3) or (c[1]<-.35 and c[2]<.70-.12*abs(c[0])) or c[2]<-.4:continue
        rr=r.uniform(.13,.20);s1=tuple(slice(max(int((c[k]-rr*2.2-lo[k])/res),0),int((c[k]+rr*2.2-lo[k])/res)+1) for k in range(3));P=[a[s1] for a in p];l=np.sqrt(sum((P[k]-c[k])**2 for k in range(3)));dd=l-rr+.014*np.sin(np.arctan2(P[0]-c[0],P[2]-c[2])*2+l*46);d[s1]=smin(d[s1],dd,.025)
    base=ell(p,(0,.16,.22),(.98,.95,1.0) if big else (.9,.93,.95));return smin(d,np.where((p[1]<-.2)&(p[2]<.66),9,base),.03)
X2=lambda p:(np.abs(p[0]),p[1],p[2])
def spk(p):
    r=RND(2);P=[]
    for i in range(44):
        a=r.uniform(-1.25,1.25);b=r.uniform(-1.05,.9);v=np.array([math.sin(a),math.sin(b)*math.cos(a)*1.05,math.cos(a)*math.cos(b)]);c=np.array([0,.06,.25]);q=c+v*np.array([.78,.82,.80])
        if q[2]<.42 or(q[1]<-.45 and q[2]<.72):continue
        P.append((tuple(q),tuple(c+v*np.array([1.22,1.25,1.34])+np.array([0,-.10,.06]))))
    return smin(sdf_scalp(p,.66,lambda x,y,z:.09+0*x),spikes(p,P),.04)
HAIR=[('buzz',lambda p,*a:sdf_scalp(p,.66,lambda x,y,z:.045+0*x,lambda x,y,z:.004*np.sin(x*90)*np.sin(y*90+z*70))),
('fade',lambda p,*a:sdf_scalp(p,.66,lambda x,y,z:.035+.20*ss(.52,.80,z),lambda x,y,z:.014*np.sin(x*26+3*np.sin(y*4))*ss(.5,.7,z))),
('short',lambda p,*a:sdf_scalp(p,.66,lambda x,y,z:.10+.20*ss(.55,1.,z)*(.7+.3*np.sin(y*3-1)))),
('quiff',lambda p,*a:smin(sdf_scalp(p,.70,lambda x,y,z:.05+.15*ss(.5,.9,z)),ell(p,(0,-.52,1.13),(.60,.46,.33))-.022*np.sin(p[0]*22+2*np.sin(p[2]*5)),.14)),
('side',lambda p,*a:smin(sdf_scalp(p,.70,lambda x,y,z:.07+.14*ss(.5,1.,z)+.03*np.exp(-((x-.34)/.03)**2)*-3*ss(.6,.8,z)),smax(ell(p,(-.22,-.50,.98),(.66,.52,.36)),p[0]-.33,.04)-.018*np.sin((p[1]*.6+p[0])*24),.08)),
('slick',lambda p,*a:slick(p,1.5)),('spiky',lambda p,*a:spk(p)),('curl',lambda p,lo,res:H_curls(p,0,lo,res)),('afro',lambda p,lo,res:H_curls(p,1,lo,res)),
('messy',lambda p,*a:H_messy(p)),('mohawk',lambda p,*a:smin(sdf_scalp(p,.66,lambda x,y,z:.03+0*x,lambda x,y,z:0*x),smax(np.hypot(p[0]/.17,np.maximum(0,np.hypot((p[1]-.12)/1.0,(p[2]-.25)/1.0)-.85)/.42)*.17-.17,.62-p[2]+.5*ss(-.2,.9,p[1])*-1,.05)-.03*np.sin(p[1]*22),.04)),
('dread',lambda p,*a:H_dread(p)),('long',lambda p,*a:sdf_long(p)),('wavy',lambda p,*a:sdf_long(p,-1.6,.085,0,-.15,.2)),('bang',lambda p,*a:sdf_long(p,-1.7,0,1)),('bob',lambda p,*a:sdf_long(p,-.62,0,1,0,.22)),
('pony',lambda p,*a:smin(slick(p),smin(tails(p,bez((.10,.85,1.0),(1.35,1.0,1.45),(1.42,.75,-.75),.20,.05,14)),cap(p,(.08,.8,.98),(.25,.86,1.12),.14,.14),.02),.03)),
('bun',lambda p,*a:smin(slick(p),smin(ell(p,(0,.16,1.42),(.36,.36,.30))-.02*np.sin(np.arctan2(p[0],p[2]-1.42)*9+np.hypot(p[0],p[2]-1.42)*24),np.hypot(np.hypot(p[0],p[1]-.14)-.26,p[2]-1.18)-.06,.02),.02)),
('pig',lambda p,*a:smin(slick(p)+.02*np.exp(-(p[0]/.02)**2),smin(tails(X2(p),bez((.86,.25,.55),(1.55,.25,.75),(1.30,.10,-.85),.20,.05,14)),cap(X2(p),(.84,.25,.55),(.98,.25,.62),.12,.12),.02),.02)),
('braid',lambda p,*a:smin(slick(p)+.02*np.exp(-(p[0]/.02)**2),braid(X2(p),[(.93-.10*i/11,.02-.75*min(1,i/6),-.25-.155*i) for i in range(10)],.145),.03))]
BEARD=['short','full','goat','must']
# ---------- لوحة عامة للقماش الملون ----------
def cmesh(name,f,lo,hi,res,col,rough=.8,**k):return mesh(name,f,lo,hi,res,mat(name,vc=True,rough=rough,**{'sheen':.35,'bump':.10,'bscale':150,**k}),col)
def paint(base,*L):
    def col(P):
        x=P[0];c=np.tile(lin(base),(len(x),1))
        for m,h in L:
            k=C(m(*P),0,1)[:,None];c=c*(1-k)+lin(h)*k
        return c
    return col
sol=lambda h:paint(h)
# ---------- القبعات ----------
B1,B2=(-1.2,-1.8,.1),(1.2,1.4,2.2)
dome=lambda p,g=0,c=(0,.08,.38),r=(.955,1.02,.94):ell(p,c,tuple(a+g for a in r))
shell=lambda p,z0,t=.06,g=0,**k:np.maximum(np.maximum(dome(p,g,**k),-(dome(p,g,**k)+t)),z0-p[2])
ang=lambda p:np.arctan2(p[0],p[1])
def cyl(p,r0,r1,z0,z1,c=(0,.08),e=1.07,rd=.04):
    h=C((p[2]-z0)/(z1-z0),0,1);R=r0+(r1-r0)*h;return smax(np.hypot(p[0]-c[0],(p[1]-c[1])/e)-R,np.abs(p[2]-(z0+z1)/2)-(z1-z0)/2,rd)
def brim(p,r,z,curl=0,t=.03,e=1.1,c=(0,.05),front=0):
    R=np.hypot(p[0]-c[0],(p[1]-c[1])/e);zb=z+curl*(np.abs(p[0])/r)**2.5-front*C(-p[1]-.5,0,1);return np.maximum(np.maximum(np.abs(p[2]-zb)-t,(R-r)),.84-R)
def ring(p,r,z,t,e=1.07,c=(0,.08),til=0):R=np.hypot(p[0]-c[0],(p[1]-c[1])/e);return np.hypot(R-r,p[2]-z-til*(p[1]))-t
def capf(p,back=0):
    q=(p[0],-p[1]+.16 if back else p[1],p[2]);x,y,z=q;an=np.arctan2(x,y);d=dome(q);d=np.maximum(np.maximum(d,-(d+.06)),.42+.03*y-z)+.010*np.exp(-((((an/(np.pi/3))+.5)%1-.5)/.02)**2)
    zb=.47-.16*(x/.8)**2+.10*(y+1.)*.9;b=np.maximum(np.abs(z-zb)-.028,(np.hypot(x/.86,(y+.62)/1.02)-1)*.8);b=np.maximum(b,-ell(q,(0,.08,.38),(.90,.97,.9)));return smin(smin(d,b,.04),ell(q,(0,.08,1.33),(.09,.09,.05)),.02)
def turban(p,k=1,tail=0,h=0):
    x,y,z=p;an=np.arctan2(x,-(y-.08));d=np.full_like(x,9.)
    for i in range(5):
        zz=.60+.15*i*k;r=.93+.10*math.sin((i+.8)/5*3.0)*1.5-(.09*i if i>2 else 0);ti=.20*(1 if i%2 else -1);d=smin(d,np.hypot((np.hypot(x,(y-.08)/1.07)-r+.05)*.8,z-zz-ti*np.sin(an+(.4*i)))-.155,.03)
    d=smin(d,ell(p,(0,.08,.62+.12*k),(.86,.92,.66+h)),.05);d=d+.016*np.sin(z*26+an*3+2*np.sin(an*2))
    if tail:d=smin(d,chain(p,[((.75,.45,.6),.17),((1.02,.25,.0),.15),((.98,-.15,-.75),.16),((.90,-.45,-1.35),.18)],.05)+.02*np.sin(x*30),.04)
    return d
def ghut(s,m,agal='#0c0c0e',wrap=0):
    ag0=agal;agal=agal or '#0c0c0e'
    s.M['ghut']=m;s.M['agal']=mat('ag',agal,.55,sheen=.5) if agal!='gold' else mat('ag','#e0a92e',.3,metal=1)
    n0=set(bpy.data.objects);s.o['swing']=wrap;s.ghutra()
    if not ag0:
        for o in set(bpy.data.objects)-n0:
            if o.name.startswith('agal'):bpy.data.objects.remove(o,do_unlink=True)
def shemc(a,b,sc=13):
    m=shem('gh');k=[n for n in m.node_tree.nodes if n.type=='TEX_CHECKER'][0];k.inputs['Scale'].default_value=sc;k.inputs['Color1'].default_value=(*lin(a),1);k.inputs['Color2'].default_value=(*lin(b),1);return m
def hij(s,c,un,pat=None):
    s.M['ghut']=mat('gh',c,.8,sheen=.45,bump=.10,bscale=170);s.M['under']=mat('un',un,.85);s.hijab()
def star(P,cx,cz,r,n=5,k=.45):
    a=np.arctan2(P[0]-cx,P[2]-cz);R=np.hypot(P[0]-cx,P[2]-cz);w=np.abs(((a/(2*np.pi/n))+.5)%1-.5)*2;return R-r*(1-(1-k)*w)
def add_sph(c,r,m,sc=(1,1,1)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=20,radius=r,location=c);o=bpy.context.object;o.scale=sc;o.data.materials.append(m);bpy.ops.object.shade_smooth();return o
G=lambda n='g',c='#e9b13b':mat(n,c,.25,metal=1)
def h_crown(s):
    def f(p):
        an=ang(p);R=np.hypot(p[0],(p[1]-.08)/1.07);top=.80+.34*np.abs(((an/(2*np.pi/10))+.5)%1-.5)**1*-2+.34;d=np.maximum(np.maximum(np.abs(R-.95-.05*(p[2]-.6))-.03,p[2]-top),.46-p[2]);return smin(d,ring(p,.955,.50,.05),.02)
    mesh('cr',f,B1,B2,.014,G())
    for i in range(10):
        a=2*np.pi*(i+.5)/10;add_sph((math.sin(a)*1.0,.08+math.cos(a)*1.07,1.17),.065,G('g2'))
        add_sph((math.sin(a)*.99,.08+math.cos(a)*1.06,.66),.06,mat('jw',['#d3222b','#1f6fd0','#1f9a5c'][i%3],.08,coat=1),(1,.6,1))
def h_santa(s):
    def f(p):
        d=smin(shell(p,.48,.2),chain(p,[((0,.1,.95),.70),((.12,.12,1.35),.46),((.55,.05,1.62),.29),((.98,-.05,1.38),.18),((1.14,-.12,1.0),.12)],.12),.1);return d+.012*np.sin(p[0]*9+p[2]*7)
    mesh('sa',f,B1,(1.5,1.4,2.2),.02,mat('sr','#c8161d',.8,sheen=.6,bump=.1));w=mat('sw','#fbfaf6',.95,sheen=.8,bump=.6,bscale=24)
    mesh('sb',lambda p:ring(p,.955,.52,.155)+.03*noise(p,16),(-1.4,-1.4,.2),(1.4,1.5,.9),.02,w);add_sph((1.17,-.14,.86),.19,w)
def h_cowboy(s):
    m=mat('cw','#8a5528',.7,sheen=.3,bump=.15);
    def f(p):
        c=smax(ell(p,(0,.08,.55),(.86,.95,.95)),-(ell(p,(0,.0,1.62),(.20,.8,.30))),.12);c=np.maximum(np.maximum(c,.48-p[2]),-9);return smin(c,brim(p,1.62,.50,.55,.03,.92),.05)
    mesh('cw',f,(-1.75,-1.6,.1),(1.75,1.7,1.8),.02,m);mesh('cb',lambda p:np.maximum(np.abs(ell(p,(0,.08,.55),(.86,.95,.95)))-.025,np.abs(p[2]-.66)-.07),B1,B2,.016,mat('cb','#2a160a',.5));add_sph((0,-.88,.67),.07,G(),(1,.4,1))
def h_fedora(s):
    def f(p):
        c=smax(ell(p,(0,.08,.55),(.84,.95,.92)),-ell(p,(0,-.1,1.55),(.16,.8,.22)),.1);c=smax(c,-ell(X2(p),(.62,-.75,1.25),(.22,.3,.3)),.1);return smin(np.maximum(c,.48-p[2]),brim(p,1.32,.50,.16,.03,1.0,front=.12),.04)
    mesh('fd',f,(-1.5,-1.5,.1),(1.5,1.6,1.8),.018,mat('fd','#4a4d55',.75,sheen=.5));mesh('fb',lambda p:np.maximum(np.abs(ell(p,(0,.08,.55),(.84,.95,.92)))-.02,np.abs(p[2]-.68)-.10),B1,B2,.016,mat('fb','#121216',.4))
def h_wiz(s):
    def f(p):
        c=chain(p,[((0,.08,.55),.86),((0,.12,1.05),.55),((.10,.12,1.5),.28),((.34,.05,1.85),.11),((.55,-.02,1.92),.04)],.1);return smin(np.maximum(c,.48-p[2])+.02*np.sin(p[2]*14+p[0]*3),brim(p,1.42,.50,.05,.03,1.),.05)
    def st(x,y,z):
        k=0*x
        for cx,cz,r in((-.35,.85,.15),(.30,1.0,.12),(-.05,1.32,.10),(.55,.68,.11),(-.6,.62,.08),(.12,.70,.10)):k=np.maximum(k,ss(.012,-.012,star((x,y,z),cx,cz,r))*(y<0))
        return k
    cmesh('wz',f,(-1.5,-1.5,.1),(1.5,1.6,2.1),.014,paint('#33207a',(st,'#ffd23f')))
def h_party(s):
    f=lambda p:smin(np.maximum(cyl(p,.62,.03,.95,2.05,(0,.05),1.),.95-p[2]),ring(p,.60,.98,.05,1.,(0,.05)),.01)
    def dots(x,y,z):an=np.arctan2(x,-(y-.05));return ss(.1,-.1,np.sin(an*4+z*9))
    cmesh('pt',f,(-.9,-.9,.8),(.9,.9,2.1),.012,paint('#ff4f8b',(dots,'#ffe04a')),.4);add_sph((0,.05,2.05),.14,mat('pp','#33c3ff',.9,sheen=.8,bump=.6,bscale=20));mesh('ps',lambda p:np.maximum(np.abs(HE(p)-.012)-.012,np.abs(p[1]+.05-.25*(p[2]-.9))-.02),(-1.1,-1.3,-1.2),(1.1,1.1,1.1),.016,s.M['black'])
def h_grad(s):
    k=mat('gr','#15151b',.75,sheen=.3);mesh('g1',lambda p:np.maximum(shell(p,.44,.08,.01),p[2]-1.15),B1,B2,.018,k)
    def f(p):x=(p[0]+p[1]*.0);a=.18;u=np.abs(p[0]*math.cos(.7)+p[1]*math.sin(.7));v=np.abs(-p[0]*math.sin(.7)+p[1]*math.cos(.7));return smax(np.maximum(u,v)-1.05,np.abs(p[2]-1.24+.10*(p[1]))-.035,.02)
    mesh('g2',f,(-1.6,-1.6,.9),(1.6,1.6,1.6),.018,k);t=mat('ta','#e9b13b',.6,sheen=.5);mesh('g3',lambda p:chain(p,[((0,0,1.28),.03),((.75,-.65,1.34),.025),((1.02,-.80,1.15),.025),((1.04,-.82,.72),.03)],.01),(-.2,-1.1,.5),(1.3,.2,1.5),.012,t);mesh('g4',lambda p:cap(p,(1.04,-.82,.72),(1.04,-.82,.44),.05,.09)+.012*np.sin(p[0]*90),(.8,-1.1,.2),(1.3,-.5,.9),.012,t)
def h_chef(s):
    w=mat('ch','#fbfbf8',.85,sheen=.4,bump=.05)
    def f(p):
        an=ang(p);d=cyl(p,.955,.93,.42,.92);t=ell(p,(0,.08,1.30),(1.12,1.12,.50));t=smin(t,np.full_like(t,9),.01)+.045*np.cos(an*13)*ss(1.6,1.0,p[2]);return smin(d,t,.06)
    mesh('ch',f,(-1.4,-1.4,.3),(1.4,1.5,2.0),.02,w)
def h_hard(s):
    m=mat('hh','#ffc400',.18,coat=1)
    def f(p):x=p[0];d=shell(p,.44,.07,.04);r=np.exp(-(x/.10)**2)+.7*np.exp(-((np.abs(x)-.34)/.06)**2);return smin(d-.045*r*ss(.55,.8,p[2]),np.maximum(np.maximum(np.abs(p[2]-.45+.08*C(-p[1]-.6,0,1))-.03,np.hypot(x/1.10,(p[1]+.02)/1.30)-1),.9-np.hypot(x,(p[1]-.08)/1.07)),.04)
    mesh('hh',f,(-1.3,-1.5,.2),(1.3,1.5,1.5),.018,m)
def h_beanie(s):
    f=lambda p:smin(shell(p,.62,.08,.02)-.02*np.abs(np.sin(ang(p)*22)),ring(p,.955,.52,.13)-.018*np.abs(np.sin(ang(p)*40)),.03)
    cmesh('bn',f,(-1.3,-1.3,.2),(1.3,1.4,1.5),.017,paint('#1f7a8c',(lambda x,y,z:ss(.02,-.02,np.abs(z-.84)-.06),'#ffffff'),(lambda x,y,z:ss(.02,-.02,np.abs(z-.84)-.025),'#e2483a'),(lambda x,y,z:ss(.67,.64,z),'#15545f')),.95,sheen=.6);add_sph((0,.08,1.42),.22,mat('pm','#ffffff',.95,sheen=.8,bump=.7,bscale=18))
def h_bucket(s):mesh('bk',lambda p:smin(cyl(p,.93,.74,.52,1.22,rd=.08),np.maximum(np.maximum(np.abs(np.hypot(p[0],(p[1]-.08)/1.07)-.95-.95*(.56-p[2]))-.03,p[2]-.58),.26-p[2]),.05)+.006*np.sin(p[2]*70),(-1.5,-1.5,.15),(1.5,1.6,1.4),.018,mat('bk','#c7b48a',.85,sheen=.4,bump=.15))
def h_beret(s):mesh('be',lambda p:smin(smin(ell((p[0]*.95+.2*(p[2]-.8),p[1],p[2]+.22*p[0]),(.18,.12,.92),(1.18,1.12,.34)),ring(p,.93,.60,.07),.08),cap(p,(.12,.1,1.2),(.16,.1,1.36),.04,.03),.02),(-1.5,-1.3,.4),(1.6,1.5,1.6),.018,mat('be','#7a1626',.9,sheen=.7,bump=.12))
def h_fez(s):
    mesh('fz',lambda p:cyl(p,.86,.66,.56,1.45,rd=.05),B1,B2,.016,mat('fz','#9c1520',.85,sheen=.6,bump=.08));k=mat('ft','#0d0d10',.7);mesh('fl',lambda p:chain(p,[((0,.08,1.48),.05),((.45,-.1,1.50),.025),((.76,-.22,1.36),.025),((.86,-.26,.95),.03),((.87,-.27,.72),.075)],.01),(-.2,-.6,.5),(1.1,.3,1.7),.013,k)
def h_head(s):
    k=mat('hp','#17181f',.35,coat=.5);n=mat('hn','#16e0c8',.4,emit=2.2);mesh('h1',lambda p:np.maximum(np.maximum(np.abs(np.hypot(p[0]/1.06,(p[2]-.12)/1.16)-1)-.045,np.abs(p[1]-.08)-.11),.05-p[2]),(-1.4,-.3,-.2),(1.4,.5,1.5),.017,k)
    for sd in(-1,1):
        bpy.ops.mesh.primitive_cylinder_add(vertices=64,radius=.34,depth=.24,location=(1.03*sd,.05,-.02),rotation=(0,math.pi/2,0));o=bpy.context.object;b=o.modifiers.new('b','BEVEL');b.width=.07;b.segments=5;o.data.materials.append(k);bpy.ops.object.shade_smooth();bpy.ops.mesh.primitive_torus_add(major_radius=.30,minor_radius=.03,location=(1.10*sd,-.02,-.02),rotation=(0,math.pi/2,0));bpy.context.object.data.materials.append(n)
    mesh('mc',lambda p:chain(p,[((-1.05,-.1,-.2),.03),((-.92,-.75,-.52),.026),((-.42,-1.16,-.62),.026),((-.34,-1.17,-.62),.065)],.01),(-1.3,-1.4,-.9),(-.1,.1,0),.014,k)
def h_viking(s):
    m=mat('vk','#8f98a3',.3,metal=1);mesh('v1',lambda p:np.minimum(shell(p,.46,.07,.03),ring(p,.985,.52,.06)),B1,B2,.018,m);mesh('v2',lambda p:np.maximum(np.abs(dome(p,.045))-.03,np.minimum(np.abs(p[0]),np.abs(p[1]-.08))-.07)+9*(p[2]<.5),B1,B2,.016,G());mesh('v3',lambda p:chain(X2(p),bez((.85,.05,.85),(1.5,.0,.9),(1.42,-.1,1.62),.19,.03,12),.05),(-1.8,-.5,.4),(1.8,.5,1.9),.02,mat('hr','#f1e6cf',.45))
def h_bunny(s):
    w=mat('bw','#fbf6f3',.9,sheen=.8,bump=.4,bscale=30)
    def e(p):q=X2(p);z=q[2]-1.62;x=q[0]-.36-.14*(z+.4);return ell((x,q[1]-.05,z),(0,0,0),(.21,.12,.62))
    def pk(x,y,z):q=np.abs(x)-.36-.14*(z-1.22);return ss(.02,-.02,np.hypot(q/.12,(z-1.62)/.45)-1)*(y<.02)
    cmesh('by',e,(-1.1,-.3,.9),(1.1,.4,2.4),.015,paint('#fbf6f3',(pk,'#ff9db4')),.9,sheen=.8);mesh('bh',lambda p:np.maximum(np.maximum(np.abs(np.hypot(p[0]/1.,(p[2]-.2)/1.02)-1)-.03,np.abs(p[1]-.05)-.06),.1-p[2]),(-1.2,-.2,0),(1.2,.3,1.4),.015,w)
def h_straw(s):
    f=lambda p:smin(np.maximum(ell(p,(0,.08,.5),(.86,.93,.75)),.48-p[2]),brim(p,1.55,.50,.12,.028,1.),.04)+.010*np.sin(np.hypot(p[0],p[1]-.08)*55+p[2]*55)*np.cos(ang(p)*50)
    cmesh('sw',f,(-1.7,-1.6,.2),(1.7,1.7,1.5),.015,paint('#e8c878',(lambda x,y,z:ss(.02,-.02,np.abs(z-.66)-.08)*(np.hypot(x,y-.08)<1.0),'#c23a2b')),.9)
def h_pirate(s):
    k=mat('pi','#14141a',.75,sheen=.4)
    def f(p):x=p[0];h=.52+.62*np.exp(-(x/.62)**2)+.10*(np.abs(x)/1.4)**2;d=np.maximum(np.maximum(np.abs(p[1]+1.04-.42*(x/1.1)**2-.10*(p[2]-.5))-.045,p[2]-h),.44-p[2]);d=np.maximum(d,np.abs(x)-1.45);return d
    def sk(x,y,z):return np.maximum(ss(.015,-.015,np.hypot(x/.16,(z-.86)/.15)-1),ss(.015,-.015,np.maximum(np.abs(x)-.085,np.abs(z-.71)-.07)))*(1-ss(.01,-.01,np.hypot((np.abs(x)-.065)/.045,(z-.85)/.05)-1))*(y<-.2)
    def tr(x,y,z):h=.52+.62*np.exp(-(x/.62)**2)+.10*(np.abs(x)/1.4)**2;return ss(.075,.055,h-z)*(y<-.1)
    cmesh('pi',f,(-1.6,-1.5,.2),(1.6,1.4,1.5),.014,paint('#17171d',(tr,'#e0ab38'),(sk,'#f6f1e6')),.75);mesh('pd',lambda p:np.maximum(dome(p,.0),.44-p[2]),B1,B2,.018,k)
def h_astro(s):
    mesh('as',lambda p:np.maximum(np.maximum(np.abs(ell(p,(0,.05,.06),(1.28,1.30,1.26)))-.05,-np.maximum(np.maximum(np.hypot(p[0]/.92,(p[2]-.06)/.80)-1,p[1]+.1),-9)),-1.05-p[2]),(-1.45,-1.45,-1.3),(1.45,1.5,1.5),.02,mat('as','#f2f4f8',.25,coat=1));mesh('ar',lambda p:np.hypot((np.hypot(p[0]/.92,(p[2]-.06)/.80)-1)*.85,p[1]+1.30*np.sqrt(C(1-(p[0]/1.28)**2-((p[2]-.06)/1.26)**2,.01,1))-.05)-.05,(-1.1,-1.4,-.95),(1.1,-.1,1.05),.015,mat('ao','#ff7a1a',.3,coat=.6))
    for sd in(-1,1):add_sph((1.27*sd,.05,.05),.2,mat('ab','#c3cad6',.3,coat=.7),(.6,1,1))
def h_kumma(s):
    def pat(x,y,z):an=np.arctan2(x,y);return C(ss(-.1,.1,np.sin(an*18)*np.sin(z*30)-.25),0,1)*(z>.5)
    f=lambda p:np.maximum(np.maximum(cyl(p,.94,.90,.44,1.12,rd=.12),-cyl(p,.86,.82,.3,1.05)),-9);cmesh('ku',f,B1,B2,.013,paint('#fbf3df',(pat,'#a3262a'),(lambda x,y,z:ss(.02,-.02,np.abs(z-.50)-.03),'#c98f1e'),(lambda x,y,z:ss(.02,-.02,np.abs(z-1.0)-.02),'#c98f1e')))
def h_massar(s):
    def pat(x,y,z):an=np.arctan2(x,y);return ss(.0,.25,np.sin(an*13+z*8)*np.sin(z*19-an*4)-.25)
    cmesh('ms',lambda p:turban(p,.95),(-1.4,-1.4,.2),(1.4,1.5,1.7),.015,paint('#5a3fa8',(pat,'#f3c94e')))
def h_taq(s,c):s.M['ghut']=mat('gh',c,.8,sheen=.45,bump=.10,bscale=170);s.short=lambda *a:None;s.taq()
def h_cap(s,c,back=0,logo=1):
    mesh('cap',lambda p:capf(p,back),(-1.1,-1.75,.1),(1.1,2.0,1.45),.018,mat('cp',c,.8,sheen=.4,bump=.1,bscale=170))
    if logo and not back:mesh('logo',lambda p:np.maximum(np.maximum(np.abs(dome(p)-.012)-.012,star(p,0,.86,.19)),p[1]),(-.3,-1.2,.6),(.3,-.4,1.1),.011,s.M['gold'])
WH=lambda c='#fbfaf6':mat('gh',c,.8,sheen=.45,bump=.10,bscale=170)
# الاسم، يغطي الشعر كله؟، الدالة
HATS=[('ghw',1,lambda s:ghut(s,WH())),('shr',1,lambda s:ghut(s,shem('gh'))),('shb',1,lambda s:ghut(s,shemc('#16181d','#f6f4ef'))),('ghn',1,lambda s:ghut(s,WH(),'')),('ghg',1,lambda s:ghut(s,WH('#f5ead0'),'gold')),
('taq',0,lambda s:h_taq(s,'#fbfaf6')),('kum',0,h_kumma),('mas',0,h_massar),('ima',0,lambda s:mesh('im',lambda p:turban(p,1.,1),(-1.4,-1.4,-1.6),(1.4,1.5,1.7),.018,WH())),('imb',0,lambda s:mesh('im',lambda p:turban(p,1.),(-1.4,-1.4,.2),(1.4,1.5,1.7),.018,WH('#17181d'))),('fez',0,h_fez),
('hjb',1,lambda s:hij(s,'#15161a','#2b2c31')),('hjt',1,lambda s:hij(s,'#0f8577','#0a2f2b')),('hjr',1,lambda s:hij(s,'#d97a94','#5b2436')),('hjc',1,lambda s:hij(s,'#e9dcc0','#fff8ea')),
('cap',0,lambda s:h_cap(s,'#b81f1f')),('cpb',0,lambda s:h_cap(s,'#1d2b4a',1)),('bea',0,h_beanie),('buc',0,h_bucket),('ber',0,h_beret),('fed',0,h_fedora),('cow',0,h_cowboy),('str',0,h_straw),('chf',0,h_chef),('hrd',0,h_hard),('grd',0,h_grad),('hed',0,h_head),('snt',0,h_santa),('pty',0,h_party),('bun',0,h_bunny),('pir',0,h_pirate),('vik',0,h_viking),('wiz',0,h_wiz),('jes',0,lambda s:(s.M.update(j1=mat('j1','#d3222b',.6,sheen=.5),j2=mat('j2','#1f9a5c',.6,sheen=.5),j3=mat('j3','#6a35ad',.6,sheen=.5)),setattr(s,'short',lambda *a:None),s.jester())),('ast',1,h_astro),('crn',0,h_crown)]
KEEP={'hed','pty','bun','crn'} # الشعر يطلع كامل معها
# ---------- النظارات ----------
def specs(s,sh,fr,ln,rx=.265,rz=.25,n=2,t=.026,bar=0,cx=.335):
    fm=fr if not isinstance(fr,str) else mat('fr',fr,.3,coat=.6);yy=lambda x:-1.15+.42*(np.abs(x)-.22)**2
    for sd in(-1,1):
        def q(p,sd=sd):
            x=(p[0]-cx*sd)*sd;z=p[2]-.11
            if sh:return sh(x,z)
            return ((np.abs(x)/rx)**n+(np.abs(z)/rz)**n)**(1/n)*rx-rx
        mesh('rim',lambda p:np.hypot(q(p),p[1]-yy(p[0]))-t,(-.85,-1.25,-.45),(.85,-.80,.62),.012,fm);mesh('ln',lambda p:np.maximum(q(p),np.abs(p[1]-yy(p[0]))-.012),(-.85,-1.25,-.45),(.85,-.80,.62),.012,ln)
    mesh('br',lambda p:np.minimum(cap(p,(-.09,-1.145,.17),(.09,-1.145,.17),t,t),cap(X2(p),(.62,-1.08,.14),(.93,0,.10),.022,.022)),(-1.,-1.25,0),(1.,.05,.3),.0135,fm)
    if bar:mesh('br2',lambda p:cap(p,(-.42,-1.145,.34),(.42,-1.145,.34),t*.8,t*.8),(-.6,-1.25,.2),(.6,-.9,.45),.012,fm)
def dk(c='#07090c',a=1.):m=mat('dl',c,.05,coat=1);m.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=a;return m
def heart(x,z):x=np.abs(x)/.31;z=(z+.02)/.30;return (np.sqrt(x*x+(z*1.05-np.sqrt(np.abs(x))*.62)**2)-.92)*.25
def catye(x,z):zz=z-.22*C(x,-.3,.4)*1.0;return ((np.abs(x)/.31)**2.6+(np.abs(zz)/(.20+.06*(x>0)))**2.6)**(1/2.6)*.25-.25
def avi(x,z):return ((np.abs(x)/(.31-.05*C(-z/.3,-1,1)))**2.4+(np.abs(z+.03)/.28)**2.4)**(1/2.4)*.27-.27
def visor(s):
    m=mat('vs','#12e0ff',.08,coat=1,emit=.8);f=lambda p:np.maximum(np.maximum(np.abs(np.hypot(p[0]/1.02,(p[1]-.05)/1.13)-1)-.035,np.abs(p[2]-.13+.05*np.abs(p[0]))-.20),p[1]+.12);cmesh('vz',f,(-1.15,-1.25,-.2),(1.15,.0,.5),.013,paint('#12151f',(lambda x,y,z:ss(.01,-.01,np.abs(z-.14+.05*np.abs(x))-.12)*(y<-.35),'#0fc7ff'),(lambda x,y,z:ss(.01,-.01,np.abs(z-.14+.05*np.abs(x)-.0)-.012)*(y<-.35),'#e8fdff')),.1,coat=1,sheen=0,bump=0)
GL=[('round',lambda s:specs(s,None,s.M['gold'],s.M['lens'])),('square',lambda s:specs(s,None,'#15120f',s.M['lens'],.30,.225,4,.036)),('avi',lambda s:specs(s,avi,s.M['gold'],dk('#2b1a08',.93),t=.02,bar=1)),('way',lambda s:specs(s,None,'#0b0b0d',dk(),.31,.235,3,.042)),('cat',lambda s:specs(s,catye,'#a3123f',s.M['lens'],t=.036)),('heart',lambda s:specs(s,heart,'#ff5d9a',dk('#ff2f6e',.80),t=.035)),('visor',visor)]
# ---------- البدلات ----------
def body(s,col,bumps=(),collar='stand',rough=.82,wide=1,name='body',sh=0,**k):
    def base(p):
        x,y,z=p;ax=np.abs(x);z=z-.34;d=ell((x,y,z),(0,.16,-2.62),(1.42*wide,.74,1.25));d=smin(d,ell((ax,y,z),(.90*wide,.16,-2.15),(.46,.46,.42)),.3)
        R=np.hypot(x/1.08,y-.10)
        if collar=='stand':d=smin(d,np.maximum(np.abs(R-.53-.05*(z+1.5))-.045,np.abs(z+1.50)-.13),.05)
        elif collar=='crew':d=smin(d,np.hypot(R-.58,z+1.60-.10*y)-.055,.02)
        elif collar=='high':d=smin(d,np.maximum(np.abs(R-.60-.12*(z+1.5))-.06,np.abs(z+1.46)-.20),.05)
        elif collar=='hood':d=smin(d,smin(np.hypot(R-.66-.10*C(y,-1,1),(z+1.50-.22*y)*.8)-.17,ell(p,(0,.72,-1.10),(.80,.42,.50)),.1),.06)
        elif collar=='fur':d=smin(d,np.hypot(R-.62,z+1.52-.12*y)-.17+.03*noise(p,17),.02)
        elif collar=='fold':d=smin(d,np.maximum(np.abs(R-.60-.55*(-1.42-z))-.035,np.abs(z+1.52+.16*C(-y,0,1)*ss(.0,.35,np.abs(x)))-.13),.02)
        return d+.012*np.sin(x*9+z*3+np.sin(z*4))*ss(-1.7,-2.1,z)
    def f(p):
        d=base(p)-sh
        for m,t in bumps:d=d-t*C(m(*p),0,1)
        return d
    return cmesh(name,f,(-1.75,-.95,-2.45),(1.75,1.25,-.55 if collar!='hood' else -.4),.0165,col,rough,**k),f
def btn(f,pts,c='#fbf8f0',r=.035,metal=0):
    m=mat('bt',c,.25,coat=.5,metal=metal)
    for x,z in pts:
        ys=np.linspace(-1.1,0,300);d=f((np.full(300,x),ys,np.full(300,z)));i=np.argmax(d<0);add_sph((x,ys[i]-.005,z),r,m,(1,.5,1))
FR=lambda y:ss(.05,-.05,y)
line=lambda t,w=.012:ss(w,-w,t)
strip=lambda c,w:lambda x,y,z:line(np.abs(x-c)-w)*FR(y)
vee=lambda w,b,t:lambda x,y,z:line(np.abs(x)-w*(z-b)/(t-b))*(z>b)*FR(y)       # فتحة على شكل V: العرض عند t
def lapel(b,w,o=.30):return lambda x,y,z:line(np.maximum(np.abs(x)-(w*(z-b)/(-1.15-b)+o*C((z-b)/.55,0,1)*C(1-(z+1.62)/.45,.35,1)),w*(z-b)/(-1.15-b)-np.abs(x)))*(z>b)*FR(y)
band=lambda z0,w:lambda x,y,z:line(np.abs(z-z0)-w)
def neck(r0,r1,zt=-1.16):return lambda x,y,z:line(np.abs(np.hypot(x/1.08,y-.1)-(r0+r1)/2)-(r1-r0)/2)*(z>-1.50+.10*np.abs(x))
def bisht(c,under='#fbfaf6',g='#d9a52e'):
    def go(s):
        o,f=body(s,paint(under,(strip(0,.075),under)),((strip(0,.08),.012),));btn(f,[(0,-1.42-i*.22) for i in range(4)])
        op=lambda x,z:.20+.10*(-1.2-z)*0+.42*C((z+1.75)/.55,0,1)
        def b(p):
            x,y,z=p;d=f(p)-.055;d=np.maximum(d,-(d+.05));return smax(d,np.minimum(op(x,z)-np.abs(x),9)-9*(y>.1),.02)
        tr=lambda x,y,z:line(np.abs(x)-op(x,z)-.085)*(y<.15);tr2=lambda x,y,z:line(np.abs(np.abs(x)-op(x,z)-.045)-.008)*(y<.15)
        cmesh('bs',b,(-1.8,-1.05,-2.45),(1.8,1.25,-1.12),.0155,paint(c,(tr,g),(tr2,'#8a5f12')),.7,sheen=.4)
        t=mat('tl',g,.4,metal=.6)
        for sd in(-1,1):mesh('ts',lambda p:np.minimum(cap(p,(.26*sd,-.86,-1.80),(.22*sd,-.90,-2.05),.014,.014),cap(p,(.22*sd,-.90,-2.05),(.22*sd,-.90,-2.22),.035,.06)),(-.4,-1.1,-2.4),(.4,-.7,-1.7),.011,t)
    return go
def thobe(c,b='#fbf8f0',pl=None):
    def go(s):o,f=body(s,paint(c,*([(strip(0,.075),pl)] if pl else [])),((strip(0,.08),.012),(lambda x,y,z:line(np.maximum(np.abs(x-.52)-.17,np.abs(z+1.98)-.02))*FR(y),.012)));btn(f,[(0,-1.10-.02-i*.24) for i in range(5)],b)
    return go
def suit(c,shirt,tie,bow=0,lap=None):
    def go(s):
        V=vee(.42,-2.12,-1.15);L=lapel(-2.12,.42);o,f=body(s,paint(c,(V,shirt),(L,lap or c),(lambda x,y,z:line(np.maximum(np.abs(x-.62)-.15,np.abs(z+1.80+.12*(x-.62))-.022))*FR(y),shirt)),((V,-.03),(L,.03),(lambda x,y,z:line(np.maximum(np.abs(x),0)-.004)*(z<-2.12)*FR(y),-.02)),'stand')
        cl=mat('sc',shirt,.7);cmesh('cl2',lambda p:np.maximum(np.maximum(np.abs(np.hypot(p[0]/1.08,p[1]-.10)-.545-.06*(p[2]+1.16))-.035,np.abs(p[2]+1.17)-.13),np.where((p[1]<0),.05-np.abs(p[0])-.35*(p[2]+1.30)*-0,-9)),(-.8,-.7,-1.4),(.8,.9,-.9),.014,sol(shirt),.7)
        if bow:mesh('bw',lambda p:smin(ell((np.abs(p[0]),p[1],p[2]),(.17,-.60,-1.26),(.155,.07,.115-.0)),ell(p,(0,-.63,-1.26),(.055,.07,.06)),.02),(-.4,-.8,-1.5),(.4,-.4,-1.0),.011,mat('bw',tie,.4,sheen=.4))
        else:
            def t(p):
                x,y,z=p;w=.06+.075*C((-1.35-z)/.7,0,1);d=f(p)-.055;d=np.maximum(d,-(d+.05));return np.minimum(smax(np.maximum(d,np.abs(x)-w),-2.35-z,.01)+9*(z>-1.30),ell(p,(0,-.62,-1.27),(.085,.075,.085)))
            cmesh('ti',t,(-.3,-1.1,-2.45),(.3,-.3,-1.1),.012,paint(tie,(lambda x,y,z:line(np.abs(((z+x)*7)%1-.5)-.12,.05),'#ffffff' if tie!='#ffffff' else tie)),.45)
    return go
def pat_camo(P):
    x,y,z=P;n=noise((x*1.6,y*1.6,z*1.6),4.2,1);m=noise((x*1.6,y*1.6,z*1.6),5.1,7);c=np.tile(lin('#6f7a45'),(len(x),1));
    for k,h in((n>.18,'#3d4a28'),(m>.28,'#a89a66'),(n<-.42,'#23261c')):c[k]=lin(h)
    return c
def f_daq(s):
    def em(x,y,z):r=np.abs(x)-.09;return line(r-.19)*FR(y)*ss(-.25,.1,np.sin(z*26)*np.sin(x*34)+.35)
    o,f=body(s,paint('#8e1420',(strip(0,.30),'#6d0c17'),(em,'#e3b23a'),(neck(.44,.70),'#e3b23a'),(lambda x,y,z:line(np.abs(np.abs(x)-.30)-.018)*FR(y),'#e3b23a')),((strip(0,.30),.015),),'stand',.7);btn(f,[(0,-1.32-i*.13) for i in range(8)],'#e9b13b',.03,1)
def f_sadri(s):
    o,f=body(s,paint('#f7f4ec',(strip(0,.075),'#f7f4ec')),((strip(0,.08),.012),));btn(f,[(0,-1.2-i*.2) for i in range(3)])
    def v(p):x,y,z=p;ax=np.abs(x);d=f(p)-.06;d=np.maximum(d,-(d+.055));d=smax(d,(.05+.42*C((z+1.95)/.7,0,1)-ax)-9*(y>.1),.02);return smax(d,ax-1.06-.0*z,.03)
    cmesh('vt',v,(-1.3,-1.05,-2.45),(1.3,1.25,-1.15),.0155,paint('#5b3a22',(lambda x,y,z:line(np.abs(np.abs(x)-(.05+.42*C((z+1.95)/.7,0,1))-.03)-.03)*(y<.1),'#3a2413')),.75);btn(lambda p:f(p)-.06,[(.12,-2.05),(.12,-2.2)],'#2a180c',.04)
def abaya(c,t,p2=None):
    def go(s):
        tr=lambda x,y,z:line(np.abs(np.abs(x)-.12)-.055)*FR(y);dg=lambda x,y,z:line(np.abs(((np.abs(x)*2+z)*5)%1-.5)-.16,.05)*tr(x,y,z);body(s,paint(c,(tr,t),(dg,p2 or c),(neck(.40,.64),t)),((tr,.012),),'crew',.75,1.03)
    return go
def f_jal(s):
    def em(x,y,z):R=np.hypot(x,(z+1.2)*1.0);return np.maximum(line(np.abs(R-.62)-.05),line(np.abs(R-.78)-.02))*FR(y)
    def dt(x,y,z):return ss(.35,.6,np.sin(x*30)*np.sin(z*30))*line(np.hypot(x,(z+1.2))-.95)*FR(y)
    body(s,paint('#a3195b',(dt,'#ffd45c'),(strip(0,.05),'#ffd45c'),(em,'#ffd45c'),(neck(.44,.66),'#ffd45c')),((em,.012),),'crew',.7)
def f_omani(s):
    e=lambda x,y,z:np.maximum(line(np.abs(np.abs(x)-.09)-.018),line(np.abs(x)-.09)*(z<-1.95)*(z>-2.0))*(z>-2.0)*FR(y);o,f=body(s,paint('#a9b8e6',(e,'#5d6fb8'),(neck(.44,.66),'#5d6fb8')),((e,.01),),'crew');t=mat('ts','#5d6fb8',.7);mesh('ts',lambda p:np.minimum(cap(p,(.10,-.62,-1.36),(.16,-.80,-1.62),.025,.022),cap(p,(.16,-.80,-1.62),(.17,-.84,-1.85),.04,.085)+.012*np.sin(p[0]*80)),(-.1,-1.1,-2.1),(.5,-.4,-1.2),.011,t)
def f_tee(s):
    sun=lambda x,y,z:line(np.hypot(x,z+1.93)-.23)*FR(y);wv=lambda x,y,z:line(np.hypot(x,z+1.93)-.23)*(z<-1.95+.03*np.sin(x*22))*FR(y);body(s,paint('#ff7a2f',(neck(.50,.68),'#c9541a'),(sun,'#ffe27a'),(wv,'#1a8fb8')),(),'crew')
def f_hood(s):
    pk=lambda x,y,z:line(np.maximum(np.abs(x)-.55,z+2.12))*FR(y);o,f=body(s,paint('#8b93a5',(pk,'#7a8295')),((pk,.03),),'hood',.9,bump=.2);w=mat('st','#f3f3f3',.8)
    for sd in(-1,1):mesh('st',lambda p:chain(p,[((.20*sd,-.72,-1.34),.024),((.24*sd,-.80,-1.62),.024),((.23*sd,-.84,-1.92),.032)],.01),(-.4,-1.1,-2.1),(.4,-.5,-1.2),.011,w)
def num(x,z,n):
    seg={'1':[(0,1,0,-1)],'7':[(-.6,1,.6,1),(.6,1,-.1,-1)],'0':[(-.55,1,.55,1),(.55,1,.55,-1),(.55,-1,-.55,-1),(-.55,-1,-.55,1)]}[n];d=np.full_like(x,9.)
    for a,b,c,e in seg:
        bx,bz=c-a,e-b;h=C(((x-a)*bx+(z-b)*bz)/(bx*bx+bz*bz),0,1);d=np.minimum(d,np.hypot(x-a-bx*h,z-b-bz*h))
    return d
def jersey(c,c2,stripes=0,n='10'):
    def go(s):
        N=lambda x,y,z:line(np.minimum(num((x+.15)/.16,(z+1.92)/.21,n[0]),num((x-.15)/.16,(z+1.92)/.21,n[1]))-.26,.06)*FR(y);L=[]
        if stripes:L.append((lambda x,y,z:line(np.abs(((x/.62)+.25)%1-.5)-.25,.02),c2))
        else:L+=[(lambda x,y,z:line(np.abs(np.abs(x)-1.02-.0*z)-.07),c2)]
        body(s,paint(c,*L,(neck(.50,.70),c2 if not stripes else '#ffffff'),(N,'#ffffff')),(),'crew',.6)
    return go
def f_lea(s):
    zp=lambda x,y,z:line(np.abs(x-.10)-.018)*FR(y);lp=lapel(-1.95,.34,.34);V=vee(.34,-1.95,-1.15);o,f=body(s,paint('#1a1512',(V,'#e9e6e0'),(lp,'#241d19'),(zp,'#c9ccd2'),(lambda x,y,z:line(np.abs(x-.62+.25*(z+2))-.013)*(z<-1.7)*(z>-2.0)*FR(y),'#c9ccd2')),((V,-.03),(lp,.045)),'fold',.28,coat=.6,sheen=0,bump=.18,bscale=45)
def f_den(s):
    V=vee(.30,-1.75,-1.15);st=lambda x,y,z:(line(np.abs(np.abs(x)-.13)-.008)+line(np.abs(z+1.68)-.008)*(np.abs(x)>.13)+line(np.abs(np.abs(x)-.62)-.008)*(z<-1.7))*FR(y);pk=lambda x,y,z:line(np.maximum(np.abs(np.abs(x)-.48)-.17,np.abs(z+1.80)-.055))*FR(y);o,f=body(s,paint('#34608f',(V,'#f4f4f4'),(pk,'#2b527c'),(st,'#e0a04a')),((V,-.03),(pk,.014)),'fold',.9,bump=.5,bscale=120);btn(f,[(0,-1.82-i*.2) for i in range(3)]+[(.48,-1.82),(-.48,-1.82)],'#c98f3a',.035,1)
def f_doc(s):
    V=vee(.40,-2.05,-1.15);L=lapel(-2.05,.40);o,f=body(s,paint('#f6f8fa',(V,'#7cc3d8'),(lambda x,y,z:line(np.maximum(np.abs(x-.60)-.16,np.abs(z+1.92)-.012))*FR(y),'#aeb8c2')),((V,-.03),(L,.03)),'fold');k=mat('sk','#1c2733',.35,coat=.4);mesh('sth',lambda p:smin(chain(X2(p),[((.50,.0,-1.12),.032),((.48,-.62,-1.42),.032),((.34,-.86,-1.80),.03),((.10,-.92,-2.02),.028)],.01),cap(p,(0,-.93,-2.02),(0,-.94,-2.2),.03,.03),.02),(-.8,-1.2,-2.4),(.8,.3,-.9),.013,k)
def f_chef(s):
    pp=lambda x,y,z:line(np.abs(x-.30*np.sign(x)*0-.0)-.36)*FR(y);o,f=body(s,paint('#fbfbf8',(neck(.44,.66),'#c5262c'),(lambda x,y,z:line(np.abs(x-.36)-.012)*FR(y),'#c5262c')),((pp,.014),),'stand');btn(f,[(a,-1.42-i*.2) for i in range(4) for a in(-.22,.22)],'#22252b',.042)
def f_santa(s):
    w=lambda x,y,z:line(np.abs(x)-.12)*FR(y);o,f=body(s,paint('#c8161d',(w,'#fbfaf6')),((w,.05),),'stand',.85,sheen=.6);fur=mat('fu','#fbfaf6',.95,sheen=.8,bump=.6,bscale=24);mesh('fc',lambda p:np.hypot(np.hypot(p[0]/1.08,p[1]-.10)-.63,p[2]+1.20-.10*p[1])-.17+.03*noise(p,17),(-1.2,-1.1,-1.6),(1.2,1.2,-.7),.018,fur);btn(f,[(0,-1.62),(0,-1.88),(0,-2.12)],'#151515',.05)
def f_ast(s):
    pn=lambda x,y,z:line(np.maximum(np.abs(x)-.34,np.abs(z+1.88)-.20))*FR(y);r=lambda x,y,z:line(np.abs(np.abs(x)-1.05)-.05);o,f=body(s,paint('#eef1f6',(pn,'#c3cad6'),(r,'#ff7a1a'),(lambda x,y,z:line(np.hypot(x+.18,z+1.82)-.055)*FR(y),'#ff3b30'),(lambda x,y,z:line(np.hypot(x,z+1.82)-.055)*FR(y),'#ffd60a'),(lambda x,y,z:line(np.hypot(x-.18,z+1.82)-.055)*FR(y),'#30d158'),(lambda x,y,z:line(np.maximum(np.abs(x)-.24,np.abs(z+1.99)-.035))*FR(y),'#1f6fd0')),((pn,.07),),'high',.6,1.04)
    mesh('rg',lambda p:np.hypot(np.hypot(p[0]/1.08,p[1]-.08)-.70,p[2]+1.12)-.09,(-1.,-1.,-1.3),(1.,1.,-.95),.015,mat('rg','#aab2c0',.25,metal=1))
def f_farm(s):
    ck=lambda a:lambda x,y,z:line(np.abs((a(x,z)*4.2)%1-.5)-.22,.04)*.55;bib=lambda x,y,z:line(np.maximum(np.abs(x)-.46,z+1.78))*FR(y);stp=lambda x,y,z:line(np.abs(np.abs(x)-.42)-.085)*(z>-1.85);o,f=body(s,paint('#d9382f',(ck(lambda x,z:x),'#ffffff'),(ck(lambda x,z:z),'#5b1410'),(stp,'#2f5a94'),(bib,'#2f5a94')),((bib,.04),(stp,.04)),'fold',.9,bump=.3);btn(f,[(.42,-1.80),(-.42,-1.80)],'#e9b13b',.05,1)
def f_camo(s):o,f=body(s,pat_camo,((strip(0,.07),.014),(lambda x,y,z:line(np.maximum(np.abs(np.abs(x)-.55)-.20,np.abs(z+1.92)-.14))*FR(y),.025)),'fold',.9)
def f_varsity(s):
    slv=lambda x,y,z:ss(.0,.03,np.abs(x)-1.0-.10*(z+1.7));q=lambda x,y,z:line(np.abs(num((x-.45)/.12,(z+1.85)/.15,'0'))-.34,.06)*FR(y);o,f=body(s,paint('#1c2f66',(slv,'#f3ead8'),(neck(.44,.68),'#f0b429'),(q,'#f0b429'),(strip(0,.02),'#f3ead8')),(),'crew',.85);btn(f,[(0.0,-1.55-i*.2) for i in range(4)],'#f3ead8',.04)
FIT=[('thw',thobe('#f8f6f0')),('thc',thobe('#e9d9b4')),('thn',thobe('#24365c','#c9a24a')),('thk',thobe('#1b1b20','#8d8d95')),('oma',f_omani),('sad',f_sadri),('bsk',bisht('#17171b')),('bsb',bisht('#6b4a2a')),('bsw',bisht('#efe3c8')),('daq',f_daq),
('abk',abaya('#15151a','#c9a24a','#8a6a20')),('abt',abaya('#1a5f63','#e8d6b0','#c9a878')),('abp',abaya('#8a5a78','#f3dfe8','#d7a9c0')),('jal',f_jal),('tee',f_tee),('hod',f_hood),('jrg',jersey('#0b8a43','#ffffff',0,'10')),('jrs',jersey('#1f4fb8','#c81f35',1,'77')),('var',f_varsity),('sbk',suit('#17181d','#fafafa','#b81f2a')),('snv',suit('#24365f','#eaf1fb','#2a7a5a')),('tux',suit('#0d0d11','#ffffff','#0d0d11',1,'#23232b')),('lea',f_lea),('den',f_den),('doc',f_doc),('chf',f_chef),('snt',f_santa),('ast',f_ast),('frm',f_farm),('cam',f_camo)]
# ---------- الرندر ----------
def shot(S,out):S.render.filepath=out;bpy.ops.render.render(write_still=True)
def names(ks):return [o for o in bpy.data.objects if o.type in('MESH','CURVE') and o.name.split('.')[0] in ks]
def purge():
    for o in list(bpy.data.objects):
        if o.type in('MESH','CURVE'):bpy.data.objects.remove(o,do_unlink=True)
    for c in(bpy.data.meshes,bpy.data.curves,bpy.data.materials):
        for b in list(c):
            if not b.users:c.remove(b)
if __name__=='__main__':
    out,px,spp=os.path.abspath(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]);os.makedirs(out,exist_ok=True);S=scene(px,spp);D=bpy.data
    def objs():return {o for o in D.objects if o.type in('MESH','CURVE')}
    def hold(os_,h=True):
        for o in os_:o.is_holdout=h
    for j in sys.argv[4:]:
        k,*a=j.split(':');t0=time.time()
        try:
            purge()
            if k=='base':
                g,i=a[0],int(a[1]);ex=a[2].split(',') if len(a)>2 else [e for e in OPEN if i==0 or e not in('laugh','sleep')]
                for e in ex:
                    F=f'{out}/{g}{i}-{e}'
                    if os.path.exists(F+'-e.png'):continue
                    purge();s=Av(g,i);s.mats();E=s.ex(e);s.skin(E);sk=objs();s.eyes(E);s.teeth(E);ot=objs()-sk
                    for o in ot:o.visible_camera=False
                    shot(S,F+'-s.png')
                    for o in ot:o.visible_camera=True
                    hold(sk);shot(S,F+'-e.png')
            elif k in('brow','beard'):
                for e in OPEN:
                    F=f'{out}/{k}-{a[0]}-{e}.png'
                    if os.path.exists(F):continue
                    purge();g=a[0] if k=='brow' else 'm';s=Av(g,0);s.mats();s.o['b']=None if k=='brow' else BEARD[int(a[0])];E=s.ex(e);s.skin(E);k=='beard' and s.eyes(E);sk=objs();(s.brows if k=='brow' else s.hairs)(E);hold(sk);shot(S,F)
            else:
                i=int(a[0]);F=f'{out}/{k}-{i}'
                if os.path.exists(F+'.png') and(k!='hair' or os.path.exists(F+'u.png')):continue
                s=Av('m',0);s.mats();s.skin(EX['calm']);sk=objs()
                if k!='fit':body(s,sol('#cccccc'),(),'crew');sk=objs()
                if k=='hair':
                    lo,hi,res=(-1.75,-1.45,-1.95),(1.75,1.5,2.0),.0195
                    for u in(0,1):
                        f=HAIR[i][1];o=mesh('hair',(lambda p:f(p,lo,res)) if not u else (lambda p:smax(f(p,lo,res),p[2]-.47-.05*p[1]+.55*C(np.abs(p[0])-.95,0,1),.03)),lo,hi,res,s.M['hair']);hold(sk);shot(S,F+('u' if u else '')+'.png');D.objects.remove(o,do_unlink=True)
                else:
                    {'hat':lambda:HATS[i][2](s),'gl':lambda:GL[i][1](s),'fit':lambda:FIT[i][1](s)}[k]();hold(sk);shot(S,F+'.png')
            print('OK',j,round(time.time()-t0,1),flush=True)
        except Exception as x:
            import traceback;print('ERR',j,repr(x),traceback.format_exc()[-300:].replace('\n',' | '),flush=True)

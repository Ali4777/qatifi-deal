import bpy,sys,os,json,math,time,numpy as np
from skimage.measure import marching_cubes
from mathutils import Vector
C=np.clip
def ss(a,b,x):t=C((x-a)/(b-a),0,1);return t*t*(3-2*t)
def smin(a,b,k):h=C(.5+.5*(b-a)/k,0,1);return b*(1-h)+a*h-k*h*(1-h)
def smax(a,b,k):return -smin(-a,-b,k)
def ell(p,c,r):
    q=[(p[i]-c[i])/r[i] for i in range(3)];l=np.sqrt(q[0]**2+q[1]**2+q[2]**2)+1e-9;m=np.sqrt((q[0]/r[0])**2+(q[1]/r[1])**2+(q[2]/r[2])**2)+1e-9;return l*(l-1)/m
def cap(p,a,b,r0,r1):
    ba=np.subtract(b,a);pa=[p[i]-a[i] for i in range(3)];h=C(sum(pa[i]*ba[i] for i in range(3))/np.dot(ba,ba),0,1);return np.sqrt(sum((pa[i]-ba[i]*h)**2 for i in range(3)))-(r0+(r1-r0)*h)
def hsh(x,s=0):return np.sin(x*12.9898+s*78.233)
def noise(p,f,s=0):return (np.sin(p[0]*f+s+1.7*np.sin(p[1]*f*.7+s))+np.sin(p[1]*f*1.13+2*s+1.3*np.sin(p[2]*f*.8))+np.sin(p[2]*f*.91+3*s+1.5*np.sin(p[0]*f*.6)))/3
def grid(lo,hi,res):
    ax=[np.arange(l,h+res,res,dtype=np.float32) for l,h in zip(lo,hi)];return np.meshgrid(*ax,indexing='ij')
def mesh(name,f,lo,hi,res,mat,col=None,uv=None):
    p=grid(lo,hi,res);d=f(p).astype(np.float32)
    v,F,_,_=marching_cubes(d,0);v=v*res+np.array(lo)
    me=bpy.data.meshes.new(name);me.vertices.add(len(v));me.vertices.foreach_set('co',v.ravel().astype(np.float32));me.loops.add(len(F)*3);me.loops.foreach_set('vertex_index',F[:,::-1].ravel().astype(np.int32));me.polygons.add(len(F));me.polygons.foreach_set('loop_start',np.arange(0,len(F)*3,3,dtype=np.int32));me.update();me.validate()
    me.polygons.foreach_set('use_smooth',np.ones(len(F),bool))
    P=[v[:,0],v[:,1],v[:,2]]
    if col is not None:
        a=me.color_attributes.new('Col','FLOAT_COLOR','POINT');c=np.ones((len(v),4),np.float32);c[:,:3]=col(P);a.data.foreach_set('color',c.ravel())
    if uv is not None:
        a=me.attributes.new('st','FLOAT_VECTOR','POINT');c=np.zeros((len(v),3),np.float32);c[:,0],c[:,1]=uv(P);a.data.foreach_set('vector',c.ravel())
    o=bpy.data.objects.new(name,me);bpy.context.scene.collection.objects.link(o);me.materials.append(mat)
    m=o.modifiers.new('s','CORRECTIVE_SMOOTH');m.factor=.5;m.iterations=3;m.smooth_type='SIMPLE';m.use_only_smooth=True
    return o
def lin(h):
    h=h.lstrip('#');c=[int(h[i:i+2],16)/255 for i in(0,2,4)];return np.array([x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in c])
def mat(name,col='#ffffff',rough=.5,vc=False,sss=0,coat=0,sheen=0,metal=0,bump=0,bscale=60,tr=0,emit=None):
    m=bpy.data.materials.new(name);m.use_nodes=True;N=m.node_tree;b=N.nodes['Principled BSDF'];I=b.inputs
    I['Base Color'].default_value=(*lin(col),1);I['Roughness'].default_value=rough;I['Metallic'].default_value=metal;I['Coat Weight'].default_value=coat;I['Coat Roughness'].default_value=.08;I['Sheen Weight'].default_value=sheen;I['Transmission Weight'].default_value=tr
    if sss:I['Subsurface Weight'].default_value=sss;I['Subsurface Radius'].default_value=(1,.35,.2);I['Subsurface Scale'].default_value=.09
    if vc:
        a=N.nodes.new('ShaderNodeVertexColor');a.layer_name='Col';N.links.new(a.outputs[0],I['Base Color'])
    if bump:
        t=N.nodes.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=bscale;t.inputs['Detail'].default_value=4;g=N.nodes.new('ShaderNodeBump');g.inputs['Strength'].default_value=bump;g.inputs['Distance'].default_value=.02
        co=N.nodes.new('ShaderNodeTexCoord');N.links.new(co.outputs['Object'],t.inputs['Vector']);N.links.new(t.outputs[0],g.inputs['Height']);N.links.new(g.outputs[0],I['Normal'])
    if emit:I['Emission Color'].default_value=(*lin(col),1);I['Emission Strength'].default_value=emit
    return m
def shem(name):
    m=mat(name,'#ffffff',.85,sheen=.3);N=m.node_tree;a=N.nodes.new('ShaderNodeAttribute');a.attribute_name='st';k=N.nodes.new('ShaderNodeTexChecker');k.inputs['Scale'].default_value=13;k.inputs['Color1'].default_value=(*lin('#c01722'),1);k.inputs['Color2'].default_value=(*lin('#f7f3ee'),1)
    mp=N.nodes.new('ShaderNodeMapping');mp.inputs['Rotation'].default_value=(0,0,.785);mp.inputs['Location'].default_value=(.013,.017,.031);N.links.new(a.outputs['Vector'],mp.inputs[0]);N.links.new(mp.outputs[0],k.inputs['Vector']);N.links.new(k.outputs[0],N.nodes['Principled BSDF'].inputs['Base Color']);return m
# ---------------- التعابير: عين فوق/تحت، ميل الجفن، حاجب (رفع،ميل،تقوس)، فم(عرض،فتح،ابتسامة،ازاحة) نظرة، ميل الراس
EX=dict(
 calm =dict(uo=27,lo=30,br=(.0,.0),m=(.27,0,.055,0),gz=(0,0),r=(0,0,3)),
 happy=dict(uo=30,lo=20,br=(.06,.0),m=(.36,.17,.12,0),gz=(0,0),r=(-3,0,-4),ck=.05),
 laugh=dict(uo=-6,lo=-1,br=(.09,.02),m=(.40,.33,.14,0),gz=(0,0),r=(-9,4,5),ck=.09),
 smug =dict(uo=8,lo=19,br=(.02,-.02),br2=(.13,.06),m=(.29,0,.06,.09),gz=(.32,.02),r=(-4,-3,7),ck=.03),
 angry=dict(uo=17,lo=20,tl=-16,br=(-.10,-.17),m=(.31,.10,-.07,0),gz=(0,-.05),r=(7,0,0),teeth=1),
 shock=dict(uo=46,lo=44,br=(.17,.03),m=(.17,.36,-.02,0),gz=(0,0),r=(-6,0,-3),ir=.8),
 sad  =dict(uo=19,lo=28,tl=15,br=(.03,.15),m=(.23,0,-.09,0),gz=(0,-.22),r=(9,3,4)),
 sleep=dict(uo=-20,lo=19,br=(.02,.04),m=(.12,.10,0,0),gz=(0,-.3),r=(12,10,6)),
 think=dict(uo=26,lo=23,br=(-.03,-.06),br2=(.14,.03),m=(.20,0,-.035,.06),gz=(-.38,.32),r=(-3,-7,-9)),
 wink =dict(uo=28,lo=22,br=(.07,0),m=(.35,.13,.12,.03),gz=(0,0),r=(-2,8,-6),ck=.06,wk=1),
 cool =dict(uo=20,lo=22,br=(.05,-.02),m=(.30,0,.07,.07),gz=(0,0),r=(-5,3,6),gl=1),
)
class Ch:
    def __init__(s,o):s.o=o;s.f=o.get('f',0);s.age=o.get('age',0)
    def head(s,p,e):
        x,y,z=p;ax=np.abs(x);q=(ax,y,z);f=s.f;w=s.o.get('w',1)
        d=ell(p,(0,.06,.22),(.86*w,.93,.92));d=smin(d,ell(p,(0,-.16,-.42),((.60 if f else .66)*w,.66,.60)),.28)
        d=smin(d,ell(p,(0,-.58,-.80),(.20 if f else .27,.20,.17)),.20)
        ck=e.get('ck',0);d=smin(d,ell(q,(.40*w,-.60,-.24+ck*.8),(.25,.22+ck,.22)),.20)
        d=smax(d,-ell(q,(.33,-1.02,.13),(.24,.20,.19)),.16)
        nz=s.o.get('nose',1)*(.86 if f else 1.06)
        n=cap(p,(0,-.86,.20),(0,-1.00,-.10),.055*nz,.10*nz);n=smin(n,ell(p,(0,-1.03,-.13),(.125*nz,.125*nz,.105*nz)),.08);n=smin(n,ell(q,(.10*nz,-.95,-.155),(.078*nz,.09,.068*nz)),.05)
        d=smin(d,n,.09)
        ear=ell(q,(.885*w,.08,-.02),(.10,.19,.26));ear=smax(ear,-ell(q,(.985*w,.02,-.01),(.075,.11,.17)),.05);d=smin(d,ear,.05)
        return d
    def lids(s,p,e,sd):
        cx,cy,cz=.33*sd,-.665,.13;x,y,z=p[0]-cx,p[1]-cy,p[2]-cz;R=.29;r=np.sqrt(x*x+y*y+z*z)
        uo,lo=e['uo'],e['lo'];
        if e.get('wk') and sd>0:uo,lo=-7,0
        tl=e.get('tl',0)
        el=np.degrees(np.arctan2(z,-y+1e-6));sx=x*sd/R  # خارج موجب
        fo=5 if s.f else 2
        up=uo+tl*(-sx)*.9-20*np.abs(sx)**2.4+fo*sx;dn=-lo+9*np.abs(sx)**2.2
        if uo<0:up=np.full_like(sx,uo)-(-4 if e.get('wk') or e['uo']==-6 else 7)*(1-sx**2)*.9
        if uo<0:dn=up-.5
        g=np.minimum(el-dn,up-el)*np.pi/180*R  # موجب داخل الفتحة
        th=R+.034+.012*np.exp(-(C(up-el,-40,0)/7)**2)
        sh=np.maximum(r-th,R-.03-r);return smax(sh,g,.018),g,up,el
    def mouth(s,p,e):
        w,o,c,sf=e['m'];x=p[0]-sf*.25;z=p[2]+.475
        t=C(x/w,-1.3,1.3);mid=c*(t*t)*1.0-c*.35+sf*.45*t
        arch=C(1-t*t,0,1)**.5
        up=mid+o*.22*arch;dn=mid-o*.95*arch-.001
        g=np.maximum(np.maximum(z-up,dn-z),(np.abs(x)-w)*.9);return g,up-.475,dn-.475,x,w
    def skin(s,e):
        def f(p):
            d=s.head(p,e)
            for sd in(-1,1):
                cx=.33*sd;hole=np.sqrt((p[0]-cx)**2+(p[1]+.665)**2+(p[2]-.13)**2)-.288
                d=smax(d,-hole,.02);l,_,_,_=s.lids(p,e,sd);d=smin(d,l,.035)
            g,_,_,_,_=s.mouth(p,e);fr=ss(-.45,-.6,p[1])
            lp=(.034 if s.f else .024);d=d-lp*np.exp(-((g-.028)/.034)**2)*fr+.020*np.exp(-(g/.012)**2)*fr*(1-ss(0,.03,-g))
            if e['m'][1]>0:
                cut=np.maximum(g+.004,p[1]+.42);d=smax(d,-cut,.025)
            # تجعيدة الابتسامة
            ck=e.get('ck',0)
            if ck or s.age:
                ln=np.abs(np.hypot(np.abs(p[0])-.02,(p[2]+.42)*.92)-.47);m=ss(-.55,-.35,p[2])*ss(-.02,-.16,p[2])*fr;d=d+(.016 if ck else .010)*np.exp(-(ln/.028)**2)*m
            if s.age:d=d+.007*np.sin(p[2]*52+np.sin(p[0]*4))*ss(.42,.5,p[2])*ss(.8,.7,p[2])*ss(-.6,-.75,p[1])
            nk=ell(p,(0,.12,-1.25),(.40 if s.f else .52,.42,.75));return smin(d,nk,.14)
        sk=lin(s.o['sk']);red=np.array([1.12,.72,.62]);lipc=lin(s.o.get('lip','#b4524c' if s.f else '#a8604f'))*(1 if s.f else 1);lipc=lipc*.6+sk*np.array([1,.55,.5])*.4
        def col(P):
            x,y,z=P;n=len(x);c=np.tile(sk,(n,1));ax=np.abs(x)
            def mix(c,t,k):return c*(1-k[:,None])+np.asarray(t)*k[:,None]
            b=np.exp(-(((ax-.46)/.20)**2+((z+.22)/.17)**2))*(y<-.3)*(.55 if s.f else .32);c=mix(c,sk*red,b)
            c=mix(c,sk*red,np.exp(-((x/.14)**2+((z+.13)/.11)**2))*(y<-.88)*.45);c=mix(c,sk*red,ss(.84,.95,ax)*(z>-.35)*.4)
            g,_,_,mx,w=s.mouth(P,e);fr=(y<-.5);k=ss(.058 if s.f else .046,.034,g)*fr*(.95 if s.f else .7);c=mix(c,lipc,k)
            if e['m'][1]>0:
                hd=s.head(P,e);k=ss(-.035,-.075,hd)*(g<.02)*fr;c=mix(c,lin('#3d0a0c'),k)
            for sd in(-1,1):
                l,gg,up,el=s.lids(P,e,sd);r=np.sqrt((x-.33*sd)**2+(y+.665)**2+(z-.13)**2);on=(r<.36)&(y<-.66)
                k=np.exp(-(C(el-up,0,60)/ (13 if s.f else 8))**2)*on*(el>up-3)*(.55 if s.f else .28);c=mix(c,(lin(s.o.get('eye','#6b3a34')) if s.f else sk*.45),k)
                k=ss(.016,.0,np.abs(gg))*on*.75*(el>up-6);c=mix(c,lin('#1a0d0a'),k)
            if s.o.get('stub'):
                k=s.bmask(P,e,'full')*.42;c=mix(c,lin(s.hc())*1.4+sk*.15,k)
            return C(c,0,1)
        return mesh('skin',f,(-1.06,-1.24,-1.75),(1.06,1.06,1.2),.0165,s.M['skin'],col)
    def hc(s):return s.o.get('hc','#1a100c')
    def surf(s,x,z,e):
        ys=np.linspace(-1.3,-.2,220);d=s.head((np.full(220,x),ys,np.full(220,z)),e);i=np.argmax(d<0);return ys[i]
    def bmask(s,P,e,k):
        x,y,z=P;ax=np.abs(x);g,up,dn,mx,w=s.mouth(P,e);nl=ss(.045,.10,g)
        if k=='full':top=-.30+.42*ss(.45,.85,ax)-.05*ss(.0,.3,ax);return ss(top+.06,top-.07,z)*ss(.35,.12,y)*nl*ss(.86,.78,ax/s.o.get('w',1)+.10*(z+.1))
        if k=='goat':return np.maximum(ss(.34,.25,ax)*ss(-.62,-.70,z)*nl, ss(.42,.36,ax)*ss(.27,.33,ax)*ss(-.38,-.44,z)*nl)*ss(-.25,-.4,y)
        if k=='must':
            c=-.335-.10*(ax/.36)**2;return ss(.085,.035,np.abs(z-c))*ss(.42,.33,ax)*ss(-.5,-.62,y)*ss(.02,.05,g)
    def hairs(s,e):
        b=s.o.get('b');
        if not b:return
        ks={'full':['full','must'],'short':['full','must'],'goat':['goat','must'],'must':['must']}[b]
        T={'full':(.13,.085),'short':(.040,.045),'goat':(.12,.075),'must':(.085,)}[b]
        def f(p):
            d=s.head(p,e);t=np.zeros_like(d)
            for k,th in zip(ks,T):
                m=s.bmask(p,e,k)
                if k!='must' and b!='short':th=th*(1+.9*ss(-.7,-1.0,p[2])*ss(.5,.1,np.abs(p[0])))
                t=np.maximum(t,th*m)
            a=np.abs(p[0]);st=.010*np.sin((p[0]*6+np.sin(p[2]*5)*.4)*12)*np.sin(p[2]*9+a*7)+.012*np.sin(p[0]*46+p[2]*10*np.sign(p[0]))
            return d-t+.022-st*ss(.02,.06,t)
        mesh('beard',f,(-1.0,-1.36,-1.3),(1.0,.4,.15),.0165,s.M['hair'])
    def brows(s,e):
        o=bpy.data.meshes;P=[]
        for sd in(-1,1):
            r,t=e['br'] if not(sd>0 and 'br2' in e) else e['br2'];pts=[]
            for u in np.linspace(0,1,9):
                x=.13+.44*u;z=.455+r+ (.075 if s.f else .05)*math.sin(u*2.4)+t*(1-u)*1.0-.05*u;y=s.surf(x,z,e)-.015;pts.append((x*sd,y,z,(.040 if s.f else .068)*(1-.72*u**1.6)*(.75+.5*min(u*4,1)*.5)))
            P.append(pts)
        def f(p):
            d=np.full_like(p[0],9)
            for pts in P:
                for a,b in zip(pts,pts[1:]):d=smin(d,cap(p,a[:3],b[:3],a[3],b[3]),.02)
            return d+.007*np.sin(p[0]*70+p[2]*40)
        mesh('brow',f,(-.72,-1.25,.15),(.72,-.45,.95),.013,s.M['hair'])
    def eyes(s,e):
        for sd in(-1,1):
            gx,gz=e['gz'];g=Vector((gx-.045*sd*-0,-1,gz)).normalized()
            bpy.ops.mesh.primitive_uv_sphere_add(segments=96,ring_count=96,radius=.272,location=(.33*sd,-.665,.13));o=bpy.context.object;me=o.data;o.rotation_euler=g.to_track_quat('Z','Y').to_euler()
            for m in('sclera','iris','pupil','ring'):me.materials.append(s.M[m])
            ir=e.get('ir',1)*(1.08 if s.f else 1)
            for q in me.polygons:
                a=math.degrees(q.center.angle(Vector((0,0,1))));q.material_index=2 if a<14.500*ir else 1 if a<29*ir else 3 if a<32.5*ir else 0;q.use_smooth=True
            if s.f and not(e['uo']<0 or (e.get('wk') and sd>0)): s.lash(e,sd)
            elif s.f:s.lash(e,sd,1)
    def lash(s,e,sd,closed=0):
        cu=bpy.data.curves.new('l','CURVE');cu.dimensions='3D';cu.bevel_depth=.011;cu.resolution_u=4
        for u in np.linspace(.45,.97,4):
            sx=u*.93;x=sx*.29;uo=e['uo'];tl=e.get('tl',0);el=uo-tl*sx*.9-20*sx**2.4+5*sx
            if closed:el=-6
            r=math.sqrt(max(.325**2-x*x,.001));a=math.radians(el);b=Vector((.33*sd+x*sd,-.665-r*math.cos(a),.13+r*math.sin(a)));q=b+Vector((sd*(.05+.075*u),-.055,(.06 if not closed else -.03)))
            sp=cu.splines.new('BEZIER');sp.bezier_points.add(1);sp.bezier_points[0].co=b;sp.bezier_points[1].co=q;sp.bezier_points[0].radius=1;sp.bezier_points[1].radius=.15
            for t in sp.bezier_points:t.handle_left_type=t.handle_right_type='AUTO'
        o=bpy.data.objects.new('l',cu);bpy.context.scene.collection.objects.link(o);cu.materials.append(s.M['black'])
    def teeth(s,e):
        if e['m'][1]<=.05:return
        w,o,c,sf=e['m']
        def f(p,low=0):
            g,up,dn,x,_=s.mouth(p,e);yy=-.80+x*x*1.0+(.03 if low else 0);d=np.abs(p[1]-yy)-.045
            H=.10 if o>.12 else .055
            zt=np.maximum(p[2]-(up+.05),(up-H)-p[2]) if not low else np.maximum(p[2]-(dn+.06),(dn-.05)-p[2])
            d=smax(smax(d,zt,.03),np.abs(x)-w*.86,.02);return d+.006*np.exp(-((((x/.088+.5)%1)-.5)/.09)**2)
        mesh('teeth',f,(-.45,-.95,-.95),(.5,-.45,-.1),.0125,s.M['teeth'])
        if e.get('teeth'):mesh('teeth2',lambda p:f(p,1),(-.45,-.95,-.95),(.5,-.45,-.1),.0125,s.M['teeth'])
        if o>.12:mesh('tongue',lambda p:ell(p,(sf*.25,-.66,-.475-c*.35-o*.82),(w*.62,.22,o*.30)),(-.4,-1,-1.1),(.4,-.3,-.3),.02,s.M['tongue'])
    # -------- الثابت: ملابس وراس
    def body(s):
        def f(p):
            x,y,z=p;ax=np.abs(x);z=z-.34;p=(x,y,z);d=ell(p,(0,.16,-2.62),(1.50 if not s.f else 1.2,.74,1.25));d=smin(d,ell((ax,y,z),(.95 if not s.f else .78,.16,-2.15),(.46,.46,.42)),.3)
            col=np.maximum(np.abs(np.hypot(x/1.08,(y-.10))-.53-.05*(z+1.5))-.045,np.abs(z+1.50)-.13);
            if s.o.get('col',1):d=smin(d,col,.05)
            d=d+.012*np.sin(x*9+z*3+np.sin(z*4))*ss(-1.7,-2.1,z)
            if s.o.get('col',1):d=d-.012*ss(.09,.075,ax)*(y<0)
            return d
        mesh('body',f,(-1.7,-.8,-2.5),(1.7,1.0,-.9),.028,s.M['cloth'])
        if s.o.get('col',1) and not s.f:
            for i in range(3):
                z=-1.40-i*.24;ys=np.linspace(-1,0,200);d=f((np.zeros(200),ys,np.full(200,z)));y=ys[np.argmax(d<0)];bpy.ops.mesh.primitive_uv_sphere_add(radius=.035,location=(0,y-.005,z));o=bpy.context.object;o.name='btn';o.scale=(1,.5,1);o.data.materials.append(s.M['teeth']);bpy.ops.object.shade_smooth()
    def ghutra(s):
        sw=s.o.get('swing',0)
        def f(p):
            x,y,z=p;ax=np.abs(x);an=np.arctan2(x,-(y-.1))
            dome=ell(p,(0,.09,.27),(.985,1.055,1.005))
            k=ss(.25,-1.5,z);a=.985+.40*k;b=1.055+.02*k;R=np.hypot(x/a,(y-.09)/b);fold=(.055*np.sin(an*13+z*1.2+1.5*np.sin(z*2.2))+.030*np.sin(an*27-z*2))*ss(.35,-.9,z)
            tube=(R-1)*a-fold;d=np.where(z>.27,dome,tube)
            d=d-.012*np.sin(x*22+3*np.sin(y*3))*ss(.95,.5,z)*ss(.1,.5,z)
            pk=.13*np.exp(-(x/.10)**2)*ss(-.6,-1,y);d=d-pk*ss(.35,.62,z)*ss(1.05,.8,z)
            sh=np.maximum(d,-(d+.062))
            # فتحة الوجه
            wd=.70+.10*ss(.2,-.6,z)-.0*z+.30*ss(-.9,-2.0,z)*(1 if sw!=1 else 0);top=.60-.22*(ax/.75)**2.2+.07*np.exp(-(x/.12)**2)
            op=np.maximum(np.maximum(ax-wd,z-top),y-.12);sh=smax(sh,-op,.03)
            return np.maximum(sh,-1.98+.05*np.sin(an*5)-z)
        def uv(P):
            x,y,z=P;s1=np.where(z>.27,np.arctan2(x,C(z-.27,1e-4,9)),np.sign(x)*(np.pi/2+(.27-z)));return s1*1.0,y*1.0
        mesh('ghutra',f,(-1.6,-1.35,-2.05),(1.6,1.35,1.42),.024,s.M['ghut'],uv=uv)
        def ag(p):
            x,y,z=p;d=np.full_like(x,9)
            for i,h in enumerate((.70,.835)):
                zz=z-(h-.10*(y+1.0)*-.55-.05);r=[.925,.82][i];R=np.hypot(x/1.0,(y-.09)/1.07);d=np.minimum(d,np.hypot((R-r)*1.0,zz)-.066)
            an=np.arctan2(x,y);return d+.008*np.sin(an*60+z*40)
        mesh('agal',ag,(-1.2,-1.2,.4),(1.2,1.4,1.3),.018,s.M['agal'])
    def hijab(s):
        def f(p):
            x,y,z=p;ax=np.abs(x);an=np.arctan2(x,-(y-.1))
            d=ell(p,(0,.10,.24),(.985,1.05,1.03));d=smin(d,ell(p,(0,.0,-.55),(.80,.80,.72)),.35)
            d=smin(d,ell(p,(0,.05,-1.35),(.80,.72,.45)),.30);d=smin(d,ell(p,(0,.12,-1.95),(1.22,.78,.62)),.30)
            w=ss(-.25,-.8,z);ln=z*8.5-x*4.2+1.6*np.sin(x*1.7)+.9*np.abs(x);d=d-(.040*np.sin(ln)+.018*np.sin(ln*2.1+1))*w*ss(-2.3,-1.6,z)
            d=d-.016*np.sin((np.hypot(x*1.05,z-.05))*19+x*2)*ss(-.2,.2,z)*ss(-.95,-.4,y)
            sh=np.maximum(d,-(d+.07))
            op=(((ax/.665)**2.3+(np.abs(z+.10)/np.where(z>-.1,.70,.80))**2.3)**(1/2.3)-1)*.62;op=np.maximum(op,y+.10);return smax(sh,-op,.05)
        mesh('hijab',f,(-1.35,-1.25,-2.5),(1.35,1.25,1.4),.022,s.M['ghut'])
        def u(p):
            d=s.head(p,EX['calm'])-.028;x,y,z=p;b=np.maximum(d,-(d+.05));return np.maximum(b,np.maximum(.50-.25*(np.abs(x)/.7)**2-z,z-.95))
        mesh('under',u,(-1,-1.2,.2),(1,.2,1.1),.02,s.M['under'])
    def taq(s):
        def f(p):
            x,y,z=p;an=np.arctan2(x,y);zz=z+.10*(y+.0);d=ell(p,(0,.08,.36),(.93,1.0,.93));d=smin(d,np.maximum(np.hypot(x/.93,(y-.08)/1.0)-1,np.abs(z-.45)-.2)*.93,.02)
            pat=np.sin(an*26)*np.sin(z*32);d=d-.010*C(pat*3,-1,1)*ss(.52,.58,zz)*ss(1.1,1.0,z)-.022*ss(.075,.05,np.abs(zz-.49));return np.maximum(np.maximum(d,-(d+.06)),.42-zz)
        mesh('taq',f,(-1.1,-1.15,.2),(1.1,1.25,1.42),.017,s.M['ghut'])
        s.short(1)
    def short(s,low=0,style=0):
        def f(p):
            x,y,z=p;ax=np.abs(x);d=s.head(p,EX['calm']);
            hl=.66-.10*(ax/.6)**2+.0*x;front=ss(hl-.03,hl+.05,z+ .55*ss(-.75,-.15,y)*(1+.25*(z<.3)));m=front*ss(-.62,-.35,z+.35*ss(.2,.8,y))*(ss(-.42,-.22,y))
            m=np.maximum(m*(ax<2),ss(hl,hl+.06,z))
            ear=ell((ax,y,z),(.93,.05,-.03),(.14,.22,.30));m=m*ss(-.02,.05,ear)
            T=.05 if low else .10+.20*ss(.55,1.0,z)*(.7+.3*np.sin(y*3-1))
            if low:m=m*ss(.62,.5,z)
            st=.018*np.sin(x*24+4*np.sin(y*3+z*2))+.010*np.sin(x*52+y*9)
            return np.where((y<-.30)&(z<.25),9,d-T*m+.02-st*m*(.4 if low else 1))
        mesh('hair',f,(-1.15,-1.25,-.7),(1.15,1.3,1.5),.018,s.M['hair'])
    def curls(s,big=0):
        rng=np.random.RandomState(4);pts=[]
        for i in range(420 if big else 260):
            u=rng.uniform(-1,1);t=rng.uniform(0,2*np.pi);r=math.sqrt(1-u*u);v=np.array([r*math.cos(t),r*math.sin(t),u])
            if big:
                q=np.array([0,.14,.16])+v*np.array([1.18,1.10,1.18])*rng.uniform(.9,1.04)
                if q[2]<-.95 or (q[1]<-.30 and q[2]<.62-.15*abs(q[0]) and abs(q[0])<.92):continue
                if q[1]<-.55 and q[2]<.3:continue
            else:
                q=np.array([0,.08,.30])+v*np.array([.93,.98,.97])*rng.uniform(.97,1.05)
                if q[2]<.05+.0*q[1] and q[1]<.3:continue
                if q[1]<-.35 and q[2]<.70-.12*abs(q[0]):continue
                if q[2]<-.4:continue
            pts.append((q,rng.uniform(.13,.20)))
        def f(p):
            d=np.full_like(p[0],9.)
            for q,r in pts:
                i=[slice(max(int((q[k]-r*2.2-lo[k])/res),0),int((q[k]+r*2.2-lo[k])/res)+1) for k in range(3)];s1=tuple(i);P=[a[s1] for a in p];dd=np.sqrt(sum((P[k]-q[k])**2 for k in range(3)))-r;an=np.arctan2(P[0]-q[0],P[2]-q[2]);dd=dd+.014*np.sin(an*2+dd*0+np.sqrt(sum((P[k]-q[k])**2 for k in range(3)))*46);d[s1]=smin(d[s1],dd,.025)
            base=ell(p,(0,.16,.22),(.98,.95,1.0) if big else (.9,.93,.95));cut=np.maximum(p[1]+.28,0)*0+np.where((p[1]<-.2)&(p[2]<.66),9,base);return smin(d,cut,.03)
        lo=(-1.5,-1.4,-1.2);res=.02;mesh('hair',f,lo,(1.5,1.5,1.6),res,s.M['hair'])
    def long(s):
        def f(p):
            x,y,z=p;ax=np.abs(x);d=ell(p,(0,.12,.24),(1.0,1.04,1.03));dr=(np.hypot(x/(1.0+.10*ss(0,-1.4,z)),(y-.22)/.86)-1)*.95;d=np.where(z>.2,d,np.maximum(dr,-1.75+.08*np.sin(x*5)-z));d=smin(d,dr+9*(z>.2)+np.maximum(-1.75-z,0),.05)
            an=np.arctan2(x-.18,np.where(z>.2,y+.1,y));st=.028*np.sin(an*17+1.2*np.sin(z*2.6))+.014*np.sin(an*39+z*2);d=d-st
            part=.66-.55*C(ax-.02,0,1)**1.35*1.0;op=np.maximum(np.maximum(z-(.70-.62*np.abs(x-.18)**1.5),ax-.80),y+.12);op=np.maximum(op,-2.2-z);d=d+.03*np.exp(-((x-.18)/.02)**2)*(z>.7);return smax(d,-op,.05)
        mesh('hair',f,(-1.35,-1.25,-1.9),(1.35,1.35,1.45),.022,s.M['hair'])
    def capp(s):
        def f(p):
            x,y,z=p;an=np.arctan2(x,y);d=ell(p,(0,.08,.38),(.955,1.02,.94));d=np.maximum(np.maximum(d,-(d+.06)),.42+.03*y-z);d=d+.010*np.exp(-((((an/(np.pi/3))+.5)%1-.5)/.02)**2)
            zb=.47-.16*(x/.8)**2+.10*(y+1.0)*.9;b=np.maximum(np.abs(z-zb)-.028,(np.hypot(x/.86,(y+.62)/1.02)-1)*.8);b=np.maximum(b,ell(p,(0,.08,.38),(.90,.97,.9))*-1);d=smin(d,b,.04);return smin(d,ell(p,(0,.08,1.33),(.09,.09,.05)),.02)
        mesh('cap',f,(-1.1,-1.75,.1),(1.1,1.2,1.45),.018,s.M['ghut']);s.short(1)
        def lg(p):return np.maximum(np.abs(ell(p,(0,.08,.38),(.955,1.02,.94))-.012)-.012,np.hypot(p[0],(p[2]-.86))-.17)
        mesh('logo',lambda p:np.maximum(lg(p),p[1]),(-.3,-1.2,.6),(.3,-.4,1.1),.012,s.M['gold'])
    def jester(s):
        H=[((-.35,0,.9),(-1.0,-.1,1.35),(-1.38,-.2,.85),'j1'),((.35,0,.9),(1.0,-.1,1.35),(1.38,-.2,.85),'j2'),((0,.0,1.0),(.05,-.25,1.75),(.10,-.75,1.65),'j3')]
        for a,b,c,m in H:
            def f(p,a=a,b=b,c=c):
                d=np.full_like(p[0],9);A,B,C2=map(np.array,(a,b,c));L=[(1-t)**2*A+2*t*(1-t)*B+t*t*C2 for t in np.linspace(0,1,14)]
                for i,(u,v) in enumerate(zip(L,L[1:])):d=smin(d,cap(p,u,v,.42*(1-i/14)+.07,.42*(1-(i+1)/14)+.07),.05)
                return d
            mesh('jh',f,(-1.6,-1.2,.35),(1.6,.8,2.0),.03,s.M[m]);bpy.ops.mesh.primitive_uv_sphere_add(radius=.13,location=c);o=bpy.context.object;o.data.materials.append(s.M['gold']);bpy.ops.object.shade_smooth()
        def band(p):
            d=ell(p,(0,.08,.34),(.96,1.03,.94));an=np.arctan2(p[0],p[1]);z=p[2];sh=np.maximum(d,-(d+.07));return np.maximum(sh,np.maximum(.50-z,z-(1.4)))
        mesh('jb',band,(-1.1,-1.2,.3),(1.1,1.25,1.4),.02,s.M['j3']);
        def bb(p):
            an=np.arctan2(p[0],p[1]);R=np.hypot(p[0]/.95,(p[1]-.08)/1.03);return np.hypot(R-1,p[2]-.52)-.085+.02*np.cos(an*16)
        mesh('jr',bb,(-1.2,-1.25,.3),(1.2,1.3,.75),.02,s.M['gold']);s.short(1)
    def glasses(s,dark):
        m=s.M['dark'] if dark else s.M['lens'];fr=s.M['frame']
        for sd in(-1,1):
            def rim(p,sd=sd):
                x=(p[0]-.335*sd);z=p[2]-.11;q=((np.abs(x)/ (.30 if dark else .265))**(2.8 if dark else 2)+(np.abs(z)/(.225 if dark else .25))**(2.8 if dark else 2))**(1/(2.8 if dark else 2))-1;yy=-1.05+.35*(np.abs(p[0])-.3)**2;return q*.25,p[1]-yy
            mesh('rim',lambda p:np.hypot(*rim(p))-.026,(-.75,-1.2,-.3),(.75,-.85,.5),.0135,fr)
            mesh('lens',lambda p:np.maximum(rim(p)[0],np.abs(rim(p)[1])-.012),(-.75,-1.2,-.3),(.75,-.85,.5),.0135,m)
        mesh('br',lambda p:np.minimum(cap(p,(-.08,-1.05,.16),(.08,-1.05,.16),.024,.024),cap((np.abs(p[0]),p[1],p[2]),(.62,-1.01,.14),(.93,.0,.10),.022,.022)),(-1.0,-1.15,0),(1.0,.05,.3),.0135,fr)
    def static(s):
        o=s.o;M=s.M={};M['skin']=mat('skin',vc=True,rough=.44,sss=.35,bump=.04,bscale=38);M['hair']=mat('hair',s.hc(),.62,sheen=.35,coat=.0);M['sclera']=mat('sc','#f7f3ee',.12,coat=1,sss=.1);M['iris']=mat('ir',o.get('iris','#5a3015'),.2,coat=1);M['ring']=mat('rg','#1c0d06',.2,coat=1);M['pupil']=mat('pu','#030202',.08,coat=1);M['black']=mat('bk','#0b0706',.4)
        M['teeth']=mat('te','#fbf8f0',.22,coat=.5,sss=.1);M['tongue']=mat('to','#c04a50',.35,sss=.3);M['cloth']=mat('cl',o.get('s','#f4f1ea'),.82,sheen=.35,bump=.12,bscale=150);M['ghut']=shem('gh') if o.get('red') else mat('gh',o.get('c','#fbfaf6'),.8,sheen=.45,bump=.10,bscale=170);M['agal']=mat('ag','#0c0c0e',.55,sheen=.5);M['under']=mat('un',o.get('un','#2a2024'),.85)
        M['gold']=mat('go','#e9b13b',.25,metal=1);M['dark']=mat('dk','#07090c',.06,coat=1);M['lens']=mat('ln','#ffffff',.02,tr=1);M['frame']=mat('fr',o.get('g') or '#15120f',.3,coat=.6);M['j1']=mat('j1','#d3222b',.6,sheen=.5);M['j2']=mat('j2','#1f9a5c',.6,sheen=.5);M['j3']=mat('j3','#6a35ad',.6,sheen=.5)
        B=bpy.data.materials;L=M['lens'].node_tree;L.nodes['Principled BSDF'].inputs['Alpha'].default_value=.10
        s.body();h=o['h'];{'ghutra':s.ghutra,'hijab':s.hijab,'taq':s.taq,'hair':s.short,'curl':lambda:s.curls(o.get('big',0)),'long':s.long,'cap':s.capp,'jester':s.jester}[h]()
        if o.get('big'):
            for sd in(-1,1):bpy.ops.mesh.primitive_torus_add(major_radius=.15,minor_radius=.022,location=(.93*sd,-.12,-.42),rotation=(math.pi/2,0,.5*sd));bpy.context.object.data.materials.append(M['gold']);bpy.ops.object.shade_smooth()
        bpy.context.view_layer.update();s.st=set(bpy.data.objects);s.base={}
    def expr(s,k):
        e=EX[k]
        for o in list(bpy.data.objects):
            if o not in s.st:bpy.data.objects.remove(o,do_unlink=True)
        s.skin(e);s.brows(e);s.eyes(e);s.teeth(e);s.hairs(e)
        if e.get('gl') or s.o.get('g'):s.glasses(e.get('gl'))
        bpy.context.view_layer.update()
        rx,ry,rz=[math.radians(a) for a in e['r']];piv=bpy.data.objects.new('pv',None);bpy.context.scene.collection.objects.link(piv);piv.location=(0,.1,-.95)
        for o in list(bpy.data.objects):
            if o.type in('MESH','CURVE') and o.name.split('.')[0]!='body' and not(o.name.startswith('btn')):
                mw=(s.base.get(o.name) or o.matrix_world).copy()
                if o in s.st:s.base.setdefault(o.name,mw.copy())
                o.parent=piv;o.matrix_parent_inverse.identity();o.matrix_basis=__import__('mathutils').Matrix.Translation((0,-.1,.95))@mw
        piv.rotation_euler=(rx,ry,rz)
def scene(px=320,spp=48):
    bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;S.render.engine='CYCLES';c=S.cycles;c.device='CPU';c.samples=spp;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.max_bounces=5;c.transparent_max_bounces=6;c.use_adaptive_sampling=True;c.adaptive_threshold=.03
    S.render.resolution_x=px;S.render.resolution_y=px;S.render.film_transparent=True;S.render.image_settings.file_format='PNG';S.render.image_settings.color_mode='RGBA';S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Punchy';S.view_settings.exposure=.62
    cam=bpy.data.cameras.new('c');cam.lens=92;co=bpy.data.objects.new('cam',cam);S.collection.objects.link(co);co.location=(0,-10.4,.35);co.rotation_euler=(Vector((0,0,-.16))-co.location).to_track_quat('-Z','Y').to_euler();S.camera=co
    def L(loc,size,en,col,t=(0,0,-.2)):
        l=bpy.data.lights.new('l','AREA');l.energy=en;l.size=size;l.color=col;o=bpy.data.objects.new('l',l);S.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
    L((-3.6,-5,3.6),2.6,520,(1,.93,.83));L((4.5,-4,.8),4,170,(.78,.88,1));L((3.4,3.6,3.2),2,620,(1,.80,.55));L((-3.8,3.2,1.5),2,330,(.55,.78,1));L((0,-3,-4.5),3,60,(1,.8,.6))
    w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.55,.62,.7,1);w.node_tree.nodes['Background'].inputs[1].default_value=.35
    return S
CAST=[
 dict(n='سالم',h='ghutra',red=1,b='full',sk='#b8754a'),dict(n='نورة',f=1,h='hijab',c='#6b2f86',s='#4d2362',sk='#dca079',iris='#6b3f1c',un='#1f1226'),dict(n='فيصل',h='ghutra',b='goat',sk='#cf8f63',w=.96),
 dict(n='ليلى',f=1,h='hijab',c='#0f8577',s='#0c5a52',sk='#cf8f63',g='#3b2417',un='#0a2f2b'),dict(n='مروان',h='curl',s='#e0661c',sk='#94562f',col=0,w=.96),dict(n='زينب',f=1,h='hijab',c='#15161a',s='#101114',sk='#e2ac85',iris='#4a3a1a',un='#2b2c31'),
 dict(n='إبراهيم',h='taq',b='full',hc='#c9c6bf',sk='#bd7c50',g='#8a6a35',age=1,nose=1.15),dict(n='ريم',f=1,h='long',hc='#3a1c0f',s='#c92a5c',sk='#e2ac85',iris='#5b6b2a',col=0),dict(n='مشعل',h='cap',c='#b81f1f',b='short',s='#22314e',sk='#cf8f63',col=0,w=1.04),
 dict(n='هند',f=1,h='hijab',c='#c9452b',s='#8a2c1b',sk='#a9673d',un='#3a130b'),dict(n='ناصر',h='ghutra',red=1,b='must',sk='#d79d72',g='#15120f',nose=1.12),dict(n='سارة',f=1,h='hijab',c='#2563b8',s='#183f78',sk='#dca079',iris='#3f5a6b',un='#0d2142'),
 dict(n='طلال',h='hair',b='short',s='#16704a',sk='#b8754a',col=0),dict(n='مريم',f=1,h='hijab',c='#e2d3b4',s='#a89468',sk='#cf8f63',un='#fff8ea'),dict(n='حمزة',h='cap',c='#efe3c6',s='#dba21f',sk='#7a4426',b='goat',col=0),
 dict(n='دانة',f=1,h='curl',big=1,hc='#2a120a',s='#e8932a',sk='#b8754a',col=0),dict(n='يوسف',h='taq',c='#efe4c8',b='must',sk='#d79d72',w=1.04),dict(n='عبدالله',h='ghutra',b='full',sk='#94562f',s='#e9dcc0'),
 dict(n='أنت',h='ghutra',b='short',sk='#cf8f63',s='#f3e2b0'),dict(n='ج',h='jester',sk='#e2ac85',s='#6a35ad',col=0)]
if __name__=='__main__':
    out,px,spp=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);jobs=[j.split(':') for j in sys.argv[4:]];os.makedirs(out,exist_ok=True)
    for i,ks in jobs:
        i=int(i);ks=[k for k in(EX if ks=='*' else ks.split(',')) if not os.path.exists(f'{out}/{i}-{k}.png')]
        if not ks:continue
        S=scene(px,spp)
        if i==19:S.camera.data.lens=76;S.camera.rotation_euler=(Vector((0,0,.12))-S.camera.location).to_track_quat('-Z','Y').to_euler()
        c=Ch(CAST[i]);c.static()
        for k in ks:
            t=time.time();c.expr(k);t1=time.time();S.render.filepath=f'{os.path.abspath(out)}/{i}-{k}.png';bpy.ops.render.render(write_still=True);print('##',i,k,round(t1-t,1),round(time.time()-t1,1),flush=True)

import bpy,math,random,sys,time
from mathutils import Vector,Matrix
W,H,SP,OUT=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
import os
D=os.path.dirname(os.path.abspath(__file__))+'/'
random.seed(7);R=random.uniform
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene;col=sc.collection
CAM=Vector((0.15,-9.2,1.25))
# ---------- materiais
def new(n):
    m=bpy.data.materials.new(n);m.use_nodes=True;t=m.node_tree;t.nodes.clear();return m,t
def N(t,ty,**k):
    n=t.nodes.new(ty)
    for a,b in k.items():setattr(n,a,b)
    return n
def math_(t,op,a,b=None):
    n=N(t,'ShaderNodeMath',operation=op)
    for i,v in enumerate((a,b)):
        if v is None:continue
        if isinstance(v,(int,float)):n.inputs[i].default_value=v
        else:t.links.new(v,n.inputs[i])
    return n.outputs[0]
def finish(t,sh,haze=95):
    o=N(t,'ShaderNodeOutputMaterial')
    c=N(t,'ShaderNodeCameraData');lp=N(t,'ShaderNodeLightPath')
    f=math_(t,'SUBTRACT',1,math_(t,'EXPONENT',math_(t,'DIVIDE',c.outputs['View Distance'],-haze)))
    f=math_(t,'MULTIPLY',f,lp.outputs['Is Camera Ray'])
    e=N(t,'ShaderNodeEmission');e.inputs[0].default_value=(.30,.17,.20,1);e.inputs[1].default_value=.8
    m=N(t,'ShaderNodeMixShader');t.links.new(f,m.inputs[0]);t.links.new(sh,m.inputs[1]);t.links.new(e.outputs[0],m.inputs[2])
    t.links.new(m.outputs[0],o.inputs['Surface'])
def ramp(t,fac,stops):
    r=N(t,'ShaderNodeValToRGB');e=r.color_ramp.elements
    while len(e)<len(stops):e.new(.5)
    for q,(p,c) in zip(e,stops):q.position=p;q.color=(*c,1)
    t.links.new(fac,r.inputs[0]);return r.outputs[0]
def noise(t,scale,detail=6,co=None):
    n=N(t,'ShaderNodeTexNoise');n.inputs['Scale'].default_value=scale;n.inputs['Detail'].default_value=detail
    if co:t.links.new(co,n.inputs['Vector'])
    return n.outputs[0]
def wpos(t):return N(t,'ShaderNodeNewGeometry').outputs['Position']
def pbr(n,c,rough=.7,metal=0,em=None,ems=0,var=.25,sc_=3,bump=.15,dirt=False):
    m,t=new(n);b=N(t,'ShaderNodeBsdfPrincipled');b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal
    p=wpos(t);f=noise(t,sc_,8,p)
    lo=tuple(x*(1-var*1.6) for x in c);hi=tuple(min(1,x*(1+var*.6)) for x in c)
    cc=ramp(t,f,[(.32,lo),(.62,hi)])
    if dirt:
        s=N(t,'ShaderNodeSeparateXYZ');t.links.new(p,s.inputs[0])
        g=math_(t,'ADD',math_(t,'MULTIPLY',s.outputs[2],-.7),math_(t,'MULTIPLY',noise(t,2.2,8,p),2.0))
        g=ramp(t,g,[(.15,(0,0,0)),(1.0,(.75,.75,.75))])
        mx=N(t,'ShaderNodeMixRGB');t.links.new(g,mx.inputs[0]);t.links.new(cc,mx.inputs[1]);mx.inputs[2].default_value=(.10,.065,.045,1);cc=mx.outputs[0]
    t.links.new(cc,b.inputs['Base Color'])
    if bump:
        bn=N(t,'ShaderNodeBump');bn.inputs['Strength'].default_value=bump;bn.inputs['Distance'].default_value=.05
        t.links.new(noise(t,28,5,p),bn.inputs['Height']);t.links.new(bn.outputs[0],b.inputs['Normal'])
    if em:b.inputs['Emission Color'].default_value=(*em,1);b.inputs['Emission Strength'].default_value=ems
    finish(t,b.outputs[0]);return m
def emit(n,c,s):
    m,t=new(n);e=N(t,'ShaderNodeEmission');e.inputs[0].default_value=(*c,1);e.inputs[1].default_value=s
    o=N(t,'ShaderNodeOutputMaterial');t.links.new(e.outputs[0],o.inputs[0]);return m
def card(n,img,em=.5,dif=1,tint=None,shadow=True):
    m,t=new(n);i=N(t,'ShaderNodeTexImage');i.image=bpy.data.images.load(D+img)
    c=i.outputs[0]
    if tint:
        q=N(t,'ShaderNodeMixRGB',blend_type='MULTIPLY');q.inputs[0].default_value=1;t.links.new(c,q.inputs[1]);q.inputs[2].default_value=(*tint,1);c=q.outputs[0]
    a=N(t,'ShaderNodeAddShader');e=N(t,'ShaderNodeEmission');e.inputs[1].default_value=em;t.links.new(c,e.inputs[0]);t.links.new(e.outputs[0],a.inputs[0])
    d=N(t,'ShaderNodeBsdfDiffuse');t.links.new(c,d.inputs[0])
    if dif:t.links.new(d.outputs[0],a.inputs[1])
    tr=N(t,'ShaderNodeBsdfTransparent');mx=N(t,'ShaderNodeMixShader');t.links.new(i.outputs[1],mx.inputs[0]);t.links.new(tr.outputs[0],mx.inputs[1]);t.links.new(a.outputs[0],mx.inputs[2])
    o=N(t,'ShaderNodeOutputMaterial');t.links.new(mx.outputs[0],o.inputs[0]);return m
white=pbr('white',(.80,.74,.64),.8,dirt=True,var=.15)
wood=pbr('wood',(.20,.10,.05),.6);iron=pbr('iron',(.02,.02,.025),.4,.6,var=0)
tile=pbr('tile',(.55,.17,.07),.8,var=.5,sc_=5,bump=.3);stone=pbr('stone',(.30,.26,.23),.85,var=.4,bump=.5)
glow=emit('glow',(1,.55,.18),2.6);dark=pbr('dark',(.03,.04,.06),.12,var=0,bump=0);bulb=emit('bulb',(1,.62,.22),16);gold=pbr('gold',(.75,.42,.08),.35,.8)
walls=[pbr('w%d'%i,c,.85,dirt=True,var=.22,bump=.25) for i,c in enumerate([(.80,.38,.06),(.05,.33,.50),(.68,.13,.12),(.10,.42,.28),(.78,.52,.16),(.42,.16,.40),(.75,.28,.22)])]
trims=[pbr('t%d'%i,c,.55,var=.2) for i,c in enumerate([(.02,.16,.36),(.55,.06,.05),(.02,.28,.16),(.70,.38,.03)])]
# ---------- geometria
def obj(n,v,f,m,smooth=False):
    me=bpy.data.meshes.new(n);me.from_pydata(v,[],f);me.materials.append(m)
    if smooth:me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    o=bpy.data.objects.new(n,me);col.objects.link(o);return o
class B: # acumulador por material
    d={}
def add(m,v,f):
    V,F=B.d.setdefault(m.name,(([]),([])));k=len(V);V+=v;F+=[tuple(i+k for i in q) for q in f]
def box(m,x0,x1,y0,y1,z0,z1):
    add(m,[(x,y,z) for x in(x0,x1) for y in(y0,y1) for z in(z0,z1)],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)])
def tube(m,a,b,r,n=8,r2=None):
    a,b=Vector(a),Vector(b);r2=r if r2 is None else r2;q=(b-a).to_track_quat('Z','Y');v=[]
    for p,rr in((a,r),(b,r2)):
        for i in range(n):
            w=2*math.pi*i/n;v.append(tuple(p+q@Vector((math.cos(w)*rr,math.sin(w)*rr,0))))
    add(m,v,[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]+[tuple(range(n))[::-1],tuple(range(n,2*n))])
def ball(m,c,r,n=8,sz=1):
    v=[];f=[]
    for j in range(n+1):
        for i in range(n*2):
            p=math.pi*j/n;w=math.pi*i/n;v.append((c[0]+r*math.sin(p)*math.cos(w),c[1]+r*math.sin(p)*math.sin(w),c[2]+r*sz*math.cos(p)))
    for j in range(n):
        for i in range(n*2):f.append((j*2*n+i,(j+1)*2*n+i,(j+1)*2*n+(i+1)%(2*n),j*2*n+(i+1)%(2*n)))
    add(m,v,f)
def arch(m,face,s,yc,z0,w,h,dep,rise,off=0):
    # painel com topo em arco; face=x da parede, s=direcao da rua
    p=[(-w/2,0),(w/2,0)]+[(w/2*math.cos(a),h+rise*math.sin(a)) for a in [math.pi*i/10 for i in range(11)]]
    n=len(p);x0,x1=face+s*off,face+s*(off+dep)
    add(m,[(x0,yc+a,z0+b) for a,b in p]+[(x1,yc+a,z0+b) for a,b in p],[tuple(range(n)),tuple(range(n,2*n))[::-1]]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)])
def lamp(p,e=22):
    l=bpy.data.lights.new('l','POINT');l.energy=e;l.color=(1,.55,.2);l.shadow_soft_size=.12;o=bpy.data.objects.new('l',l);o.location=p;col.objects.link(o)
def lantern(x,y,z,s):
    tube(iron,(x,y,z+.42),(x+s*.55,y,z+.42),.022);tube(iron,(x,y,z+.1),(x+s*.4,y,z+.42),.016);q=x+s*.55
    tube(bulb,(q,y,z),(q,y,z+.24),.05,8,.085);tube(iron,(q,y,z+.25),(q,y,z+.38),.15,6,.02);tube(iron,(q,y,z-.04),(q,y,z),.07,6)
    for k in range(6):
        w=k*math.pi/3;tube(iron,(q+.06*math.cos(w),y+.06*math.sin(w),z),(q+.13*math.cos(w),y+.13*math.sin(w),z+.26),.009,4)
def house(side,y0,wid,hh,wm,tm,k):
    s=-side;x=side*4.1;y1=y0+wid;bk=side*9
    a,b=sorted((x,bk));box(wm,a,b,y0,y1,0,hh)
    def fb(m,ya,yb,za,zb,d):
        p,q=sorted((x-s*.02,x+s*d));box(m,p,q,ya,yb,za,zb)
    fb(tm,y0,y1,0,.75,.05)
    for yy in(y0,y1-.28):fb(white,yy,yy+.28,0,hh,.09)
    fb(white,y0,y1,hh-.32,hh-.12,.12);fb(white,y0-.03,y1+.03,hh-.12,hh,.24)
    fl=2 if hh<7 else 3;fh=(hh-.3)/fl;n=max(2,round(wid/1.6))
    for l in range(fl):
        if l:fb(white,y0,y1,l*fh-.03,l*fh+.1,.11)
        for j in range(n):
            yc=y0+.28+(wid-.56)*(j+.5)/n;door=l==0 and (j+k)%2==0
            z0=0.02 if door else l*fh+(.95 if l==0 else .22);w=.92;h=(2.1 if door else 1.25 if l==0 else 1.75)
            lit=random.random()<.7
            arch(white,x,s,yc,z0-.0,w+.26,h+.05,.09,.33);arch(glow if lit else dark,x,s,yc,z0+.03,w,h,.02,.24,.09)
            for q in(-.23,0,.23):fb(tm,yc+q-.018,yc+q+.018,z0,z0+h+(.22 if q==0 else .17),.135)
            for q in range(1,4):fb(tm,yc-w/2,yc+w/2,z0+h*q/4-.018,z0+h*q/4+.018,.135)
            fb(tm,yc-w/2,yc+w/2,z0+h-.03,z0+h+.03,.14)
            if door:
                fb(tm,yc-w/2,yc-.04,z0,z0+1.2,.15);fb(tm,yc+.04,yc+w/2,z0,z0+1.2,.15);ball(gold,(x+s*.18,yc+.1,1.1),.035,5);fb(stone,yc-.7,yc+.7,0,.13,.4)
            else:
                for sg in(-1,1): # venezianas abertas
                    ya=yc+sg*w/2;c=Vector((x+s*.1,ya,0));dr=Vector((s*.28,sg*.38,0))
                    for q in range(9):
                        z=z0+h*(q+.05)/9;e=c+dr
                        add(tm,[(c.x,c.y,z),(e.x,e.y,z),(e.x,e.y,z+h/9*.8),(c.x,c.y,z+h/9*.8)],[(0,1,2,3)])
                    tube(tm,(c.x,c.y,z0),(c.x,c.y,z0+h),.022,4);tube(tm,(c.x+dr.x,c.y+dr.y,z0),(c.x+dr.x,c.y+dr.y,z0+h),.022,4)
                if l==0:fb(white,yc-.65,yc+.65,z0-.1,z0,.2)
            if l==1:
                fb(stone,yc-.68,yc+.68,z0-.13,z0-.02,.55);X=x+s*.5
                tube(iron,(X,yc-.64,z0+.8),(X,yc+.64,z0+.8),.028)
                for q in range(12):yy=yc-.64+1.28*q/11;tube(iron,(X,yy,z0),(X,yy,z0+.8),.011,4)
                for yy in(yc-.64,yc+.64):tube(iron,(x,yy,z0+.8),(X,yy,z0+.8),.022,5)
                for q in range(9): # flores
                    c=(X+R(-.08,.12),yc+R(-.5,.5),z0+R(.02,.25));ball(leaf,c,R(.08,.13),4);ball(random.choice(flags),(c[0]+s*.08,c[1],c[2]+.07),.05,4)
    # telhado de telhas
    ex=x+s*.5;rx=x-s*2.4;ez=hh+.02;rz=hh+1.25
    add(tile,[(ex,y0,ez),(ex,y1,ez),(rx,y1,rz),(rx,y0,rz)],[(0,1,2,3)])
    c=int(wid/.21)
    for i in range(c):
        yy=y0+(i+.5)*wid/c
        for q in range(8):
            f0,f1=q/8,(q+1.12)/8;tube(tile,(ex+(rx-ex)*f0,yy,ez+(rz-ez)*f0+.055),(ex+(rx-ex)*f1,yy,ez+(rz-ez)*f1+.02),.095,7,.075)
    if k%2:box(white,*sorted((rx+s*.6,rx+s*1.2)),y0+.8,y0+1.4,hh+.5,hh+2);box(tile,*sorted((rx+s*.5,rx+s*1.3)),y0+.7,y0+1.5,hh+2,hh+2.12)
    lantern(x+s*.05,y0+wid*.5,2.55,s);lamp((x+s*.75,y0+wid*.5,2.5),30)
leaf=pbr('leaf',(.05,.20,.04),.7,bump=0)
def cloth(n,c):
    m,t=new(n);d=N(t,'ShaderNodeBsdfDiffuse');d.inputs[0].default_value=(*c,1);u=N(t,'ShaderNodeBsdfTranslucent');u.inputs[0].default_value=(*c,1)
    x=N(t,'ShaderNodeMixShader');x.inputs[0].default_value=.5;t.links.new(d.outputs[0],x.inputs[1]);t.links.new(u.outputs[0],x.inputs[2]);finish(t,x.outputs[0]);return m
flags=[cloth('f%d'%i,c) for i,c in enumerate([(.85,.05,.05),(.95,.55,.02),(.03,.30,.75),(.04,.50,.15),(.85,.12,.45),(.9,.85,.75)])]
for side in(-1,1):
    y=-7.5;k=0 if side<0 else 3
    while y<33:
        wd=random.choice([3.6,4.6,5.2]);house(side,y,wd,random.choice([5.7,6.2,6.6,8.3]) if y>-2 else 6.4,walls[(k*2+(side>0))%7],trims[(k+(side>0))%4],k);y+=wd;k+=1
# chao: pedras
random.seed(11)
m,t=new('ground');b=N(t,'ShaderNodeBsdfPrincipled');p=wpos(t)
vs=N(t,'ShaderNodeVectorMath',operation='MULTIPLY');t.links.new(p,vs.inputs[0]);vs.inputs[1].default_value=(1,.8,1)
ve=N(t,'ShaderNodeTexVoronoi',feature='DISTANCE_TO_EDGE');vc=N(t,'ShaderNodeTexVoronoi')
for q in(ve,vc):q.inputs['Scale'].default_value=5.6;q.inputs['Randomness'].default_value=.75;t.links.new(vs.outputs[0],q.inputs['Vector'])
hs=N(t,'ShaderNodeSeparateColor');t.links.new(vc.outputs['Color'],hs.inputs[0])
cc=ramp(t,hs.outputs[0],[(0,(.10,.085,.09)),(.5,(.22,.17,.15)),(1,(.36,.27,.21))])
ed=ramp(t,ve.outputs[0],[(.01,(.12,.1,.1)),(.09,(1,1,1))])
mx=N(t,'ShaderNodeMixRGB',blend_type='MULTIPLY');mx.inputs[0].default_value=1;t.links.new(cc,mx.inputs[1]);t.links.new(ed,mx.inputs[2]);t.links.new(mx.outputs[0],b.inputs['Base Color'])
t.links.new(ramp(t,noise(t,.7,5,p),[(.42,(.16,.16,.16)),(.6,(.62,.62,.62))]),b.inputs['Roughness'])
hh=math_(t,'ADD',math_(t,'MINIMUM',ve.outputs[0],.14),math_(t,'MULTIPLY',noise(t,22,5,p),.03))
bn=N(t,'ShaderNodeBump');bn.inputs['Strength'].default_value=.9;bn.inputs['Distance'].default_value=.35;t.links.new(hh,bn.inputs['Height']);t.links.new(bn.outputs[0],b.inputs['Normal']);finish(t,b.outputs[0])
obj('g',[(-60,-20,0),(60,-20,0),(60,130,0),(-60,130,0)],[(0,1,2,3)],m)
for s in(-1,1):box(stone,*sorted((s*3.05,s*4.2)),-12,42,0,.14)
# igreja no fim da rua
K0={k:len(a[0]) for k,a in B.d.items()};cy=50;cw=pbr('church',(.78,.70,.58),.8,var=.18,dirt=True);ct=pbr('ctrim',(.75,.36,.05),.7)
box(cw,-4,4,cy,cy+12,0,11);add(cw,[(-4,cy,11),(4,cy,11),(2.6,cy,13),(1,cy,14.6),(0,cy,15),(-1,cy,14.6),(-2.6,cy,13)]+[(x,cy+.8,z) for x,z in[(-4,11),(4,11),(2.6,13),(1,14.6),(0,15),(-1,14.6),(-2.6,13)]],[tuple(range(7)),tuple(range(7,14))[::-1]]+[(i,(i+1)%7,7+(i+1)%7,7+i) for i in range(7)])
box(ct,-4.1,4.1,cy-.25,cy,10.7,11.1);box(gold,-.09,.09,cy,cy+.15,15,17);box(gold,-.6,.6,cy,cy+.15,16.1,16.3)
for s in(-1,1):
    x=s*5.5;box(cw,x-1.8,x+1.8,cy-.6,cy+3,0,15)
    for q in(5,11,15):box(ct,x-2,x+2,cy-.8,cy+3.2,q-.25,q+.15)
    for xx in(x-1.7,x+1.7):box(ct,xx-.18,xx+.18,cy-.72,cy-.5,0,15)
    box(glow,x-.6,x+.6,cy-.65,cy-.6,12,13.8);ball(glow,(x,cy-.55,13.8),.6,8)
    ball(ct,(x,cy+1.2,15.1),1.9,10,1.15);tube(ct,(x,cy+1.2,17),(x,cy+1.2,18.8),.3,8,.05);box(gold,x-.06,x+.06,cy+1.1,cy+1.2,18.6,20);box(gold,x-.4,x+.4,cy+1.1,cy+1.2,19.3,19.45)
box(wood,-1.1,1.1,cy-.12,cy,0,4);tube(ct,(0,cy-.15,12.2),(0,cy,12.2),1.25,24);tube(glow,(0,cy-.2,12.2),(0,cy-.1,12.2),1.05,24)
box(iron,-.06,.06,cy-.3,cy-.2,12.2,13);box(iron,-.05,.55,cy-.3,cy-.2,12.15,12.27)
for x in(-2.4,2.4):box(ct,x-.75,x+.75,cy-.1,cy,5.8,9);box(glow,x-.55,x+.55,cy-.15,cy-.05,6,8.8)
for k_,(V_,F_) in B.d.items():
    for i in range(K0.get(k_,0),len(V_)):
        q=V_[i];V_[i]=(q[0]*.56+.1,36+(q[1]-50)*.7,q[2]*.92)
# bandeirinhas + lampadas
def rope(y,z,sag,dy=0):
    n=26;prev=None
    for i in range(n+1):
        u=i/n;p=Vector((-4.2+8.4*u,y+dy*(u-.5),z-sag*4*u*(1-u)))
        if prev:
            tube(iron,prev,p,.01,4)
            d=(p-prev);a,b=prev+d*.1,prev+d*.9;q=R(-.12,.12);h=.36;w=Vector((0,q,-h))
            mid=(a+b)/2+Vector((0,q*.7,-h*.68));add(flags[i%6],[tuple(a),tuple(b),tuple(b+w),tuple(mid),tuple(a+w)],[(0,1,2,3,4)])
        if i%3==1:ball(bulb,p+Vector((0,-.03,.03)),.042,6)
        prev=p
for y,z,sg,dy in[(-3.4,5.0,.5,.8),(-.5,5.5,.7,-1),(5,5.2,.6,1.2),(14,5.2,.7,-.8)]:rope(y,z,sg,dy)
# barraca
def stall(x,y,s):
    for a in(-.8,.8):
        for b in(-1.2,1.2):tube(wood,(x+a,y+b,0),(x+a,y+b,2.2 if a*s<0 else 2.6),.045)
    n=10
    for i in range(n):
        y0,y1=y-1.4+2.8*i/n,y-1.4+2.8*(i+1)/n;mm=flags[0] if i%2 else flags[5];hi,lo=x+s*.9,x-s*1.1
        add(mm,[(hi,y0,2.65),(hi,y1,2.65),(lo,y1,2.15),(lo,y0,2.15),(lo,y1,1.88),(lo,(y0+y1)/2,1.8),(lo,y0,1.88)],[(0,1,2,3),(3,2,4,5,6)])
    box(wood,x-.75,x+.75,y-1.2,y+1.2,.8,.9)
    for i in range(9):yy=y-1.2+i*.27;box(wood,x-s*.8-.02,x-s*.8+.02,yy,yy+.24,.05,.8)
    for i in range(60):ball(random.choice(fruit),(x+R(-.65,.65),y+R(-1.1,1.1),.97+R(0,.12)),.085,6)
    ball(bulb,(x,y-.6,1.95),.06,6);lamp((x-s*.2,y-.6,1.8),16)
fruit=[pbr('fr%d'%i,c,.4,var=.1,bump=0) for i,c in enumerate([(.9,.35,.02),(.85,.6,.03),(.7,.05,.03),(.35,.5,.05)])]
stall(2.75,.6,1);stall(-2.7,6,-1);stall(2.7,12,1)
# caixotes caidos
for x,y,a in[(-2.5,-3.2,.4),(-2.9,-2.4,1.0),(2.2,-2.6,.2)]:
    c,s=math.cos(a),math.sin(a);z=.0
    for q in range(4):
        for (px,py,lx,ly) in((0,-.3,.4,.02),(0,.3,.4,.02),(-.4,0,.02,.3),(.4,0,.02,.3)):
            v=[(x+c*(px+i*lx)-s*(py+j*ly),y+s*(px+i*lx)+c*(py+j*ly),z+q*.12+k*.095) for i in(-1,1) for j in(-1,1) for k in(0,1)]
            add(wood,v,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)])
    for i in range(22):ball(random.choice(fruit[:3]),(x+R(-.32,.32),y+R(-.22,.22),.42+R(0,.1)),.08,7)
for i in range(26):ball(random.choice(fruit[:3]),(R(-2.6,2.4),R(-5.8,-1.5),.075),.075,7)
for i in range(260): # confete e bandeirinhas no chao
    x,y,a,l=R(-3,3),R(-8,12),R(0,6.3),R(.04,.1);c,s=math.cos(a)*l,math.sin(a)*l;h=R(.015,.07)
    add(random.choice(flags),[(x+c,y+s,.02),(x-s,y+c,h),(x-c,y-s,.02),(x+s,y-c,h*.7)],[(0,1,2,3)])
for i in range(170): # brasas no ar
    y=R(-5,30);ball(emberm if (emberm:=bpy.data.materials.get('ember') or emit('ember',(1,.25,.04),14)) else None,(R(-4,4),y,R(.4,9)),R(.008,.02)*(1+y/18 if y>0 else 1),4)
# vulcao
from mathutils import noise as mn
vy=170;v=[];f=[];nr,na=90,220
for j in range(nr+1):
    r=9+95*(j/nr)**1.25
    for i in range(na):
        w=2*math.pi*i/na;z=82*math.exp(-(r-9)/38);d=Vector((math.cos(w)*2.2,math.sin(w)*2.2,r*.02))
        g=mn.fractal(d*2.2,1,2,5)*(3+r*.13)+abs(mn.noise(Vector((math.cos(w)*7,math.sin(w)*7,r*.012))))*-r*.18*min(1,(r-9)/20)
        v.append((r*math.cos(w),vy+r*math.sin(w),z+g*(.4 if j<2 else 1)-6))
for j in range(nr):
    for i in range(na):f.append((j*na+i,(j+1)*na+i,(j+1)*na+(i+1)%na,j*na+(i+1)%na))
m,t=new('volc');b=N(t,'ShaderNodeBsdfPrincipled');b.inputs['Roughness'].default_value=.95;p=wpos(t)
t.links.new(ramp(t,noise(t,.12,9,p),[(.35,(.025,.018,.03)),(.65,(.12,.075,.08))]),b.inputs['Base Color'])
bn=N(t,'ShaderNodeBump');bn.inputs['Distance'].default_value=4;t.links.new(noise(t,.25,9,p),bn.inputs['Height']);t.links.new(bn.outputs[0],b.inputs['Normal']);finish(t,b.outputs[0],420)
vol=obj('vulcao',v,f,m,True)
# rios de lava seguindo a encosta
lava,t=new('lava');e=N(t,'ShaderNodeEmission');t.links.new(ramp(t,noise(t,.5,6,wpos(t)),[(.35,(.8,.02,.0)),(.52,(1,.11,.0)),(.68,(1,.42,.02))]),e.inputs[0]);e.inputs[1].default_value=1.7;o=N(t,'ShaderNodeOutputMaterial');t.links.new(e.outputs[0],o.inputs[0])
def river(i0,w0,jmax,sd):
    q=[];w=i0
    for j in range(0,jmax):
        w+=mn.noise(Vector((j*.16,sd,0)))*2.6;c=int(round(w))%na;hw=w0*(1-j/jmax*.75)*(1+.4*mn.noise(Vector((j*.5,sd,3))))
        P=Vector(v[j*na+c]);q+=[(P.x-hw,P.y-1.6,P.z+1.1),(P.x+hw,P.y-1.6,P.z+1.1)]
    add(lava,q,[(2*j,2*j+1,2*j+3,2*j+2) for j in range(jmax-1)])
fr=int(na*.75)
for a,b_,c,d in[(fr,2.6,75,1),(fr-14,1.7,60,5),(fr+15,2.0,66,9),(fr+27,1.1,48,13),(fr-28,1.2,50,17),(fr+6,1.0,42,21)]:river(a,b_,c,d)
# cartoes: fumaca, fogo, gente
def plane(m,c,w,h,rot=0,base=False):
    c=Vector(c)
    if base:c=c+Vector((0,0,h/2))
    o=obj('card',[(-w/2,0,-h/2),(w/2,0,-h/2),(w/2,0,h/2),(-w/2,0,h/2)],[(0,1,2,3)],m);uv=o.data.uv_layers.new()
    for i,q in enumerate([(0,0),(1,0),(1,1),(0,1)]):uv.data[i].uv=q
    o.matrix_world=Matrix.Translation(c)@Matrix.Rotation(rot,4,'Y');return o
hot=[card('sh%d'%i,'smoke%d.png'%i,1.9,0,(1,.17,.02)) for i in range(3)]
mid=[card('sm%d'%i,'smoke%d.png'%i,.55,0,(.85,.32,.22)) for i in range(3)]
cold=[card('sc%d'%i,'smoke%d.png'%i,.42,0,(.36,.27,.36)) for i in range(3)]
for i in range(85):
    u=i/84;z=74+u*120;sp=5+u*u*85+u*12;x=R(-1,1)*sp+u*14;sz=(20+u*48)*R(.75,1.2)
    core=1-abs(x-u*14)/(sp+1);mat=hot if u<.13 else (mid if R(0,1)<(.65-u)*core*1.6 else cold)
    plane(random.choice(mat),(x,150+u*12-i*.12,z),sz,sz,R(0,6.28))
for i in range(14):plane(random.choice(hot),(R(-7,7),148-i*.1,74+R(0,16)),R(10,20),R(10,20),R(0,6))
for i in range(22): # bombas de lava com rastro
    a=R(-1.2,1.2);d=R(22,75);P=Vector((math.sin(a)*d,140,80+math.cos(a)*d*.75));q=Vector((math.sin(a),0,math.cos(a)*.8-.15)).normalized();r=R(.35,1.0)
    ball(lava,P,r,6);tube(lava,P-q*r*9,P,.03,6,r*.75)
fire=[card('fi%d'%i,'fire%d.png'%i,2.3,0) for i in range(2)]
for x,y,w,h in[(1.5,10.5,1.9,2.9),(-2.1,17.2,1.5,2.3),(1.6,24,2.6,3.8),(-3.2,30,3,4.5),(3.3,20,1.6,2.6),(-2.9,9.6,1.0,1.7)]:
    plane(random.choice(fire),(x,y,0),w,h,0,True);lamp((x,y-.6,1.2),170)
    for q in range(5):plane(random.choice(cold),(x+R(-.4,.8)+q*.3,y+.4,h*.8+q*1.0),1.6+q*.7,1.6+q*.7,R(0,6))
    for q in range(6):a=q*1.05;tube(wood,(x+math.cos(a)*w*.4,y+math.sin(a)*.5,0),(x-math.cos(a)*.1,y,.7),.08)
for n,x,y,h in[('v1',1.22,-.9,1.62),('v2',-1.75,1.2,1.55),('v3',1.0,3.6,1.7),('v4',-1.0,5.2,1.7),('v5',.35,6.8,1.6),('v3',-1.9,9.5,1.7),('v1',-.2,11.5,1.7),('v2',1.6,14,1.6),('v5',-1.0,15,1.6),('v4',.6,17,1.7)]:
    plane(card('x%s%.1f'%(n,y),n+'.png',.42,.85),(x,y,-.05),h*880/1360,h,R(-.05,.05),True)
blob=card('blob','blob.png',0,1)
def contact(x,y,w):
    q=plane(blob,(0,0,0),w,w*.5);q.matrix_world=Matrix.Translation((x,y-.02,.035))@Matrix.Rotation(-math.pi/2,4,'X')
contact(-.3,-4.9,1.35);contact(1.27,-.92,.7);contact(-1.75,1.18,.7);contact(1.05,3.58,.7);contact(-1,5.18,.7)
hero=plane(card('hero','hero2.png',.5,.72),(-.3,-4.85,-.065),2.12*255/390,2.12,0,True)
for n,(V,F) in B.d.items():obj('m_'+n,V,F,bpy.data.materials[n],n in('leaf','tile') or n.startswith('fr'))
# ceu
def spot(loc,to,e,c,ang,sz):
    l=bpy.data.lights.new('sp','SPOT');l.energy=e;l.color=c;l.spot_size=ang;l.spot_blend=.6;l.shadow_soft_size=sz
    q=bpy.data.objects.new('sp',l);q.location=loc;q.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();col.objects.link(q)
spot((.55,-2.2,4.7),(-.5,-5.6,0),4200,(1,.55,.25),1.0,.04)
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;t=w.node_tree;t.nodes.clear();tc=N(t,'ShaderNodeTexCoord');s=N(t,'ShaderNodeSeparateXYZ');t.links.new(tc.outputs['Generated'],s.inputs[0])
sky=ramp(t,s.outputs[2],[(0,(.85,.30,.12)),(.16,(.42,.17,.22)),(.36,(.05,.16,.24)),(.8,(.012,.05,.11))])
mp=N(t,'ShaderNodeMapping');mp.inputs['Scale'].default_value=(1,1,3.2);t.links.new(tc.outputs['Generated'],mp.inputs[0])
cl=ramp(t,noise(t,3.2,9,mp.outputs[0]),[(.46,(0,0,0)),(.72,(.8,.8,.8))]);mx=N(t,'ShaderNodeMixRGB');t.links.new(cl,mx.inputs[0]);t.links.new(sky,mx.inputs[1]);mx.inputs[2].default_value=(.10,.17,.21,1)
bg=N(t,'ShaderNodeBackground');t.links.new(mx.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=.85;o=N(t,'ShaderNodeOutputWorld');t.links.new(bg.outputs[0],o.inputs[0])
def light(ty,loc,to,e,c,size):
    l=bpy.data.lights.new('k',ty);l.energy=e;l.color=c
    if ty=='SUN':l.angle=size
    else:l.size=size
    o=bpy.data.objects.new('k',l);o.location=loc;o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();col.objects.link(o)
light('SUN',(9,24,17),(0,0,0),3.6,(1,.50,.24),.02)
light('AREA',(-2.5,-10,4.5),(0,-4,1.2),75,(.72,.85,1),3)
light('AREA',(0,27,5),(0,36,9),2600,(1,.72,.42),5)
c=bpy.data.cameras.new('c');cam=bpy.data.objects.new('c',c);col.objects.link(cam);cam.location=CAM
cam.rotation_euler=(Vector((0,0,2.42))-CAM).to_track_quat('-Z','Z').to_euler();cam.rotation_euler=(Vector((0,0,2.42))-CAM).to_track_quat('-Z','Y').to_euler();cam.rotation_euler.rotate_axis('Z',.025)
c.sensor_fit='VERTICAL';c.sensor_height=36;c.lens=27;c.clip_end=1000;c.dof.use_dof=True;c.dof.focus_distance=(Vector((-.42,-4.85,1))-CAM).length;c.dof.aperture_fstop=2.4
sc.camera=cam;sc.render.engine='CYCLES';cy_=sc.cycles;cy_.samples=SP;cy_.use_denoising=True;cy_.max_bounces=5;cy_.diffuse_bounces=2;cy_.glossy_bounces=2;cy_.transparent_max_bounces=40;cy_.sample_clamp_indirect=4;cy_.use_adaptive_sampling=True;cy_.adaptive_threshold=.04
sc.render.resolution_x=W;sc.render.resolution_y=H;sc.view_settings.view_transform='AgX'
try:sc.view_settings.look='AgX - Medium High Contrast'
except Exception as e:print(e)
sc.render.filepath=OUT;t0=time.time();bpy.ops.render.render(write_still=True);print('RENDER',round(time.time()-t0,1),'s')

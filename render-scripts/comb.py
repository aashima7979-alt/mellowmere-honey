from lib import *
import numpy as np
mode,A=args()
W,H=(1152,648); s=reset(W,H,int(os.environ.get('SMP','18'))); SS=float(os.environ.get('SS','0')); s.view_settings.exposure=.45; s.cycles.max_bounces=5; s.cycles.transmission_bounces=4; s.cycles.diffuse_bounces=2; s.cycles.glossy_bounces=2
sky('#e08a1c','#ffc861',.35)
wax=mat('wax','#f0930a',.42,sss=SS,sscale=.12,noise_amt=.12,noise_scale=3,bump=.35,bump_scale=16)
capm=mat('cap','#ffbf3c',.55,sss=SS,sscale=.12,bump=.5,bump_scale=9,noise_amt=.08,noise_scale=2)
hon=mat('hon','#d96a00',.05,trans=.35,ior=1.49,coat=.6,emit=.18)
back=mat('back','#b9640c',.6,sss=0)
P=1.0; Ro=P/math.sqrt(3); depth=1.15; NX,NY=17,13
cells=[(((i+(j%2)*.5)-NX/2)*P,(j-NY/2)*P*math.sqrt(3)/2,i,j) for j in range(NY) for i in range(NX)]
rg=random.Random(5)
# walls: hex top -> rounded inner
K=24; v=[];f=[]
def hexr(a,r): # radius of hexagon (pointy top) at angle a
    k=(a-math.pi/6)%(math.pi/3)-math.pi/6
    return r*math.cos(math.pi/6)/math.cos(k)
for x,y,i,j in cells:
    jx,jy=rg.uniform(-.012,.012),rg.uniform(-.012,.012); rings=[]
    for (kind,scale,z) in (('h',1.0,.0),('h',.965,.022),('m',.9,.012),('m',.868,-.05),('m',.862,-.3),('m',.85,-depth)):
        base=len(v); rings.append(base)
        for q in range(K):
            a=2*math.pi*q/K+math.pi/2; rh=hexr(a-math.pi/2+math.pi/6*0,Ro)
            r=rh*scale if kind=='h' else lerp(rh,Ro*.9,.45)*scale
            oo=(0,0) if scale==1 else (jx,jy)
            wob=.02*noise.noise(Vector((x+math.cos(a),y+math.sin(a),1.3)))
            v.append((x+oo[0]+r*math.sin(a),y+oo[1]+r*math.cos(a),z+wob))
    for A0,B0 in zip(rings,rings[1:]):
        for q in range(K):
            w=(q+1)%K; f.append((A0+q,B0+q,B0+w,A0+w))
walls=mesh('walls',v,f,wax)
mesh('floor',[(-20,-20,-depth),(20,-20,-depth),(20,20,-depth),(-20,20,-depth)],[(0,1,2,3)],back)
# honey + cap discs
def disc(name,rings,m,fan=True):
    v=[(0,0,0)];f=[]
    for r in range(1,rings+1):
        for q in range(K):
            v.append((0,0,0))
    if fan:
        for q in range(K): f.append((0,1+q,1+(q+1)%K))
    for r in range(rings-1):
        for q in range(K):
            a=1+r*K+q;b=1+r*K+(q+1)%K; f.append((a,a+K,b+K,b))
    return mesh(name,v,f,m)
hs=[];cs=[]
unit=[]
for q in range(K):
    a=2*math.pi*q/K+math.pi/2; rh=hexr(a-math.pi/2,Ro); r=lerp(rh,Ro*.9,.45)*.875; unit.append((r*math.sin(a),r*math.cos(a)))
hd=disc('honey',6,hon); 
hv=[(0,0,0)]
for r in range(1,7):
    u=r/6
    for q in range(K): hv.append((unit[q][0]*u,unit[q][1]*u,.045*u**5))
hd.data.vertices.foreach_set('co',np.array(hv,'f').ravel()); hd.data.update(); hd.location=(99,0,0)
for (x,y,i,j) in cells:
    o=dup(hd,(x,y,-depth+.02)); hs.append((o,rg.uniform(-.06,.06),rg.random()))
RC=9
for (x,y,i,j) in cells:
    o=disc('cap',RC,capm,False); o.location=(x,y,-.035); o.rotation_euler=(0,0,0); cs.append(o)
def setcap(o,c,sd):
    if c<=.01: o.hide_render=True; return
    o.hide_render=False
    rin=1-c; pts=[]
    pc=None
    for r in range(0,RC+1):
        u=max(.004,rin)+(1-max(.004,rin))*((r-1)/(RC-1)) if r else 0
        for q in range(K if r else 1):
            wob=(.03*noise.noise(Vector((unit[q][0]*u*5+sd*50,unit[q][1]*u*5,sd*9))))
            lip=.03*math.exp(-((u-rin)/.06)**2) if c<.98 else 0
            z=.05*(1-u*u)+wob*(1-u**4)+lip
            pts.append((unit[q][0]*u,unit[q][1]*u,z))
    pts[0]=(unit[0][0]*rin,unit[0][1]*rin,pts[1][2])
    me=o.data; me.vertices.foreach_set('co',np.array(pts,'f').ravel()); me.update()
# centre fan shouldn't cover the hole
for o in cs:
    pass
bee,w=make_bee(1.0); set_wings(w,0,rest=True)
bees=[inst(bee,(0,0,0),s=.62) for _ in range(4)]
BP=[ # path keys (x,y,heading)
 [(0,(-1.6,-1.0,.5)),(1,(-.2,-.1,.75))],
 [(0,(2.9,.7,2.5)),(1,(2.0,1.8,2.2))],
 [(0,(-4.0,2.4,-.4)),(1,(-2.6,2.3,.1))],
 [(0,(3.6,-2.6,1.9)),(1,(3.3,-1.2,1.75))]]
sun((58,-30,-30),3.2,'#ffe9c4',3)
area((-6,7,5),(0,1,0),3,420,'#ffb84d'); area((6,-3,6),(0,0,0),3,90,'#ffe9d0')
def state(t):
    for k,((x,y,i,j),(h,d,r)) in enumerate(zip(cells,hs)):
        # wave from lower-left to upper-right
        u=((x+8.5)/17*.6+(y+5.6)/11.2*.4)
        lv=ease((t*1.75-u*.75-.02+d)/.42); cap=ease((t*1.75-u*.75-.62+d)/.30)
        lv=max(lv,.12+.1*r)
        h.location.z=lerp(-depth+.03,-.115,lv); setcap(cs[k],cap,r)
    for b,p in zip(bees,BP):
        x,y,a=path(p,t); st=math.sin(t*60+x)
        b.location=(x,y,.47); b.rotation_euler=(.02*st,-.03,a+.05*math.sin(t*22+y))
    c=path([(0,(-2.4,-5.4,3.4)),(.5,(-.6,-5.6,4.4)),(1,(1.3,-6.2,6.2))],t); g=path([(0,(-1.2,-.7,.1)),(.5,(-.2,0,0)),(1,(.35,.15,0))],t)
    cam(c,g,48,lerp(1.1,2.4,t),g)
if mode=='test':
    s.render.resolution_percentage=int(os.environ.get('PCT','50'))
    for t in A: state(t); render(f'./out/t_comb_{t}.jpg')
else:
    N,a,b=map(int,A)
    for i in range(a,b): state(i/(N-1)); render(f'./out/comb/{i:03d}.jpg')

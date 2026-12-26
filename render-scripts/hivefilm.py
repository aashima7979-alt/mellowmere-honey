from world import *
mode,A=args(); s=reset(1152,648,int(os.environ.get('SMP','18'))); s.view_settings.exposure=.6
s.cycles.max_bounces=4; s.cycles.diffuse_bounces=2; s.cycles.glossy_bounces=2; s.cycles.transparent_max_bounces=8
sky('#e9f6ff','#3f9fe6',.95,'#a9dcfa'); sun((50,6,-30),4.4,'#ffdf9e',2.5)
gz,fl,_=meadow()
H=hive(PAL[0]); 
for (x,y,r,k) in [(-3.0,2.6,.25,1),(2.9,2.9,-.3,2),(-1.4,5.6,.1,3),(1.7,6.3,-.1,1)]: hive(PAL[k],(x,y,gz(x,y)),r,1,False)
bee,w=make_bee(.12,'bs')
rg=random.Random(2); B=[]
for i in range(26):
    o=inst(bee,(0,0,0),s=.07 if i>5 else .085); B.append((o,rg.uniform(1.0,3.6),rg.uniform(.7,2.9),rg.uniform(0,6.28),rg.choice((-1,1))*rg.uniform(1.4,3.0),rg.uniform(0,6.28)))
walk=[inst(bee,(0,0,0),s=.075) for _ in range(5)]
def state(t):
    set_wings(w,t*400)
    e=seg(t,.34,.74)
    H['roof'].location.z=1.72+e*1.75; H['roof'].rotation_euler=(0,0,.0+e*.22)
    H['super'].location.z=1.25+e*1.05; H['excl'].location.z=1.22+e*.66; H['brood'].location.z=.49+e*.2
    for (o,r,z,p,sp,q) in B:
        a=p+sp*t*1.6; rr=r*(1+.18*math.sin(a*2+q)); zz=z+.28*math.sin(a*1.7+q)
        x,y=rr*math.cos(a),rr*math.sin(a)*.8-.3; o.location=(x,y,zz); o.rotation_euler=(0.15,-.1,a+math.copysign(math.pi/2,sp))
    for i,o in enumerate(walk):
        u=(i*.23+t*1.1)%1; o.location=(-.35+i*.17,lerp(-1.02,-.72,u),lerp(.455,.52,u)); o.rotation_euler=(0,-.22,math.pi/2+.4*math.sin(i*2+t*9))
    c=path([(0,(-1.7,-8.6,1.35)),(.34,(-.9,-6.0,1.7)),(.72,(1.4,-8.4,3.1)),(1,(2.5,-8.3,3.5))],t)
    g=path([(0,(-.2,0,1.95)),(.34,(-.75,0,1.5)),(.72,(-1.15,0,2.0)),(1,(-1.1,-.3,2.1))],t)
    cam(c,g,lerp(34,33,seg(t,.3,.75)),1.0,(0,-.4,1.3))
if mode=='test':
    s.render.resolution_percentage=int(os.environ.get('PCT','50'))
    for t in A: state(t); render(f'./out/t_hive_{t}.jpg')
else:
    N,a,b=map(int,A)
    for i in range(a,b): state(i/(N-1)); render(f'./out/hive/{i:03d}.jpg')

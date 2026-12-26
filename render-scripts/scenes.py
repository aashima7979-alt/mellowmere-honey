from world import *
mode,A=args(); which=os.environ['SC']; Q=int(os.environ.get('SMP','20')); s=reset(1152,648,Q); s.view_settings.exposure=.6
s.cycles.max_bounces=5; s.cycles.diffuse_bounces=2; s.cycles.glossy_bounces=2; s.render.resolution_percentage=int(os.environ.get('PCT','100'))
O='./out/'
if which!='winter': sky('#e9f6ff','#3f9fe6',.95,'#a9dcfa')
if which=='flower':
    sun((48,10,-40),4.4,'#ffe2a6',2.5); area((-3,-3,2.5),(0,0,.8),2,60,'#ffffff')
    gz,fl,_=meadow(dens=.55); 
    bee,w=make_bee(.9)
    st=mat('st2','#69a03c',.7,bump=.3); pm=mat('pt2','#ffffff',.55,noise_amt=.04,bump=.25,bump_scale=25); pk=mat('pt3','#f283ad',.55,noise_amt=.06,bump=.25,bump_scale=25); cy=mat('cy2','#ffb511',.9)
    def big(loc,rot,sc,p,np_=19):
        e=bpy.data.objects.new('e',None); link(e); e.location=loc; e.rotation_euler=rot; e.scale=(sc,)*3
        for ring in (0,1):
            for i in range(np_):
                a=2*math.pi*(i+ring*.5)/np_; o=ellipsoid('p',(.34,.075,.014),(math.cos(a)*.42,math.sin(a)*.42,-.02*ring),p,None,22,10,lambda q:Vector((q.x,q.y*(1+.25*q.x),q.z+2.2*q.x*q.x))); o.rotation_euler=(R.uniform(-.1,.1),-.16+ring*.12,a); o.parent=e
        for i in range(210):
            r=.185*math.sqrt(i/210); a=i*2.39996; o=ellipsoid('c',(.0125,.0125,.03),(r*math.cos(a),r*math.sin(a),.07*(1-(r/.2)**2)),cy,None,8,6); o.parent=e
        o=ellipsoid('cb',(.19,.19,.06),(0,0,0),cy); o.parent=e
        o=tube('s',[(0,0,-.02),(.05,.03,-.7),(-.05,0,-1.6)],.03,st); o.parent=e
    big((.55,-1.9,1.05),(.42,-.28,0),.8,pm); big((-.62,-1.2,.86),(.5,.3,1),.62,pk); big((1.75,-.9,.95),(.45,-.1,2),.6,pk); big((-1.75,-.4,.75),(.4,.2,2),.55,pm)
    b=inst(bee,(0,0,0),s=.2); b2=inst(bee,(0,0,0),s=.13)
    def state(i,N):
        p=2*math.pi*i/N; set_wings(w,2*math.pi*i*13/N)
        b.location=(.38+.05*math.sin(p),-2.08+.02*math.cos(p),1.50+.035*math.sin(2*p)); b.rotation_euler=(.05*math.sin(p),.30+.04*math.cos(p),.22+.06*math.sin(p))
        b2.location=(-1.0+.16*math.cos(p),-.7,1.75+.09*math.sin(p)); b2.rotation_euler=(.1,-.1,.5+.2*math.sin(p))
        cam((-.25+.05*math.sin(p),-4.6,1.75),(.05,-1.9,1.27),50,1.3,(.38,-2.1,1.5))
elif which=='door':
    sun((50,6,-30),4.4,'#ffdf9e',2.5); gz,fl,_=meadow(); H=hive(PAL[2])
    for (x,y,r,k) in [(-3.0,2.6,.25,0),(2.9,2.9,-.3,1),(-1.4,5.6,.1,3)]: hive(PAL[k],(x,y,gz(x,y)),r,1,False)
    bee,w=make_bee(.35); bb,ww=make_bee(.35,'walk'); 
    fly=[inst(bee,(0,0,0),s=.075) for _ in range(8)]; wk=[inst(bb,(0,0,0),s=.075) for _ in range(5)]
    def state(i,N):
        u0=i/N; set_wings(w,2*math.pi*i*13/N)
        for k,o in enumerate(fly):
            p=2*math.pi*(u0+k*.37); r=random.Random(k); cx,cy,cz=(-1.0+k*.33,-1.3-r.random()*.9,.75+r.random()*.75); d=1 if k%2 else -1
            o.location=(cx+.3*math.cos(p)*d,cy+.16*math.sin(p),cz+.08*math.sin(2*p)); o.rotation_euler=(.1,-.1,math.atan2(.16*math.cos(p),-.3*math.sin(p)*d))
        for k,o in enumerate(wk):
            p=2*math.pi*(u0+k*.21); o.location=(-.36+k*.18+.012*math.sin(p),-.86+.05*math.sin(p+k)+(.04 if k%2 else -.04),.486); o.rotation_euler=(.22*math.cos(k),-.12,math.pi/2+(math.pi if k%3==0 else 0)+.25*math.sin(p))
        cam((-1.35,-3.7,1.05),(-.28,-.7,.80),42,1.4,(-.1,-.9,.6))
elif which=='water':
    sun((46,10,-40),4.2,'#ffe6b4',3); gz,fl,_=meadow(dens=.8); bee,w=make_bee(.8); set_wings(w,0,True)
    z=.34; ter=mat('ter','#e8794f',.8,noise_amt=.1,bump=.3); y0=-2.3
    o=lathe('dish',[(0,z-.12),(.8,z-.12),(1.0,z+.10),(1.06,z+.10),(1.05,z+.04),(.86,z-.2),(0,z-.2)],ter,80); o.location=(0,y0,0)
    o=lathe('ped',[(.3,-.1),(.22,.1),(.4,z-.18)],ter); o.location=(0,y0,0)
    wa=mat('wat','#bfe9f7',.02,trans=.9,ior=1.2,shadow='#e8fbff',bump=.08,bump_scale=5); o=lathe('wat',[(.975,z+.05),(0,z+.05)],wa,80); o.location=(0,y0,0)
    rg=random.Random(4); cs=['#f3e7d3','#c9b9a6','#a7b4bd','#e2c39a','#ffffff','#8f9aa3']; ps=[]
    for i in range(46):
        a=i*2.4;r=.86*math.sqrt(i/46); q=rg.uniform(.09,.15); x,y=r*math.cos(a),r*math.sin(a); o=ellipsoid('pb',(q*1.2,q,q*.72),(x,y0+y,z-.03+rg.uniform(0,.05)),mat('pb%d'%(i%6),cs[i%6],.45,noise_amt=.12,noise_scale=8),None,22,14); o.rotation_euler=(0,0,rg.uniform(0,3)); ps.append((x,y0+y,o.location.z+q*.72))
    pick=[]
    for k in range(4,46):
        if all(math.hypot(ps[k][0]-ps[q][0],ps[k][1]-ps[q][1])>.5 for q in pick) and math.hypot(ps[k][0],ps[k][1]-y0)<.78: pick.append(k)
    for i,k in enumerate(pick[:6]): x,y,zz=ps[k]; inst(bee,(x,y,zz+.075),(0,.16,i*1.7+.4),.115)
    b3=inst(bee,(-.75,-2.6,.95),(.1,-.1,.3),.115)
    def state(i,N): cam((-.5,-5.1,1.75),(-.1,-2.25,.42),46,1.6,(0,-2.6,.4))
elif which=='winter':
    sky('#ffd9c2','#4d6fb0',.75,'#b9c6ea'); sun((66,8,-50),2.6,'#ffcfa0',3); s.view_settings.exposure=1.0
    gz,fl,_=meadow(snow=True); H=hive(PAL[0],snow=True)
    for (x,y,r,k) in [(-3.0,2.6,.25,1),(2.9,2.9,-.3,2),(-1.4,5.6,.1,3)]: hive(PAL[k],(x,y,gz(x,y)),r,1,False,True)
    gl=bpy.data.lights.new('g','POINT'); gl.energy=7; gl.color=(1,.5,.12); gl.shadow_soft_size=.05; o=link(bpy.data.objects.new('g',gl)); o.location=(0,-.86,.56)
    fm=mat('flake','#ffffff',.9,emit=.6); fk=ellipsoid('fk',(.016,)*3,(0,0,-9),fm,None,8,6); rg=random.Random(1)
    for _ in range(420): dup(fk,(rg.uniform(-5,5),rg.uniform(-6,5),rg.uniform(0,5)),s=rg.uniform(.6,1.5))
    def state(i,N): cam((-1.5,-7.6,1.5),(.3,0,1.5),38,1.4,(0,-.7,1.2))
elif which=='keeper':
    sun((50,6,-30),4.4,'#ffdf9e',2.5); gz,fl,_=meadow(); H=hive(PAL[1]); H['roof'].location=(1.25,-.05,.12); H['roof'].rotation_euler=(0,.0,.5)
    hive(PAL[0],(3.0,3.2,gz(3,3.2)),-.3,1,False); hive(PAL[2],(-3.4,3.4,gz(-3.4,3.4)),.3,1,False)
    su=mat('suit','#fffaf0',.85,noise_amt=.04,bump=.35,bump_scale=9); gl=mat('glv','#f2b03a',.7,bump=.3); bt=mat('boot','#4e9fce',.4); st=mat('straw','#f0c268',.85,noise_amt=.12,noise_scale=30,bump=.8,bump_scale=40); band=mat('hb','#e8638f',.6); skin=mat('sk','#b9754a',.6)
    K=bpy.data.objects.new('K',None); link(K); K.location=(-1.5,-.3,0); K.rotation_euler=(0,0,.12)
    def a(o): o.parent=K; return o
    for sx in (-1,1): a(tube('leg',[(sx*.17,0,.95),(sx*.19,0,.5),(sx*.19,0,.2)],[.17,.15,.145],su)); a(ellipsoid('bt',(.15,.24,.15),(sx*.19,-.06,.12),bt)); a(tube('bt',[(sx*.19,0,.12),(sx*.19,0,.36)],.155,bt))
    a(lathe('body',[(0,.78),(.30,.8),(.37,.95),(.36,1.2),(.31,1.5),(.2,1.68),(0,1.72)],su))
    a(ellipsoid('hd',(.2,.21,.235),(0,-.01,1.93),skin)); 
    for sx in (-1,1): a(ellipsoid('ey',(.024,.02,.03),(sx*.075,-.2,1.95),mat('ey','#21120a',.2)))
    a(tube('sm',[(-.06,-.205,1.86),(0,-.222,1.84),(.06,-.205,1.86)],.011,mat('smm','#6d2f1c',.5)))
    vm=mat('veil','#3a3f4a',.8,alpha=.3); a(lathe('veil',[(.40,2.12),(.38,1.9),(.36,1.68),(.28,1.58)],vm))
    a(lathe('hat',[(0,2.36),(.18,2.35),(.24,2.28),(.25,2.14),(.52,2.08),(.53,2.10),(.52,2.115),(.25,2.17)],st)); a(lathe('hb',[(.256,2.14),(.258,2.21)],band))
    for sx in (-1,1): a(tube('arm',[(sx*.30,0,1.52),(sx*.46,-.22,1.22),(sx*.36,-.56,1.30)],[.125,.12,.11],su)); a(ellipsoid('gl',(.09,.1,.1),(sx*.36,-.62,1.32),gl))
    wood=mat('wd','#d9a566',.7,noise_amt=.15); cb=mat('cb','#f3a419',.35,noise_amt=.18,noise_scale=9,bump=1.2,bump_scale=34,coat=.5)
    a(box('tb',(1.0,.07,.06),(0,-.66,1.42),wood,.01)); a(box('bb',(.82,.05,.04),(0,-.66,.90),wood,.01)); 
    for sx in (-1,1): a(box('sb',(.04,.06,.5),(sx*.40,-.66,1.15),wood,.008))
    a(box('cmb',(.76,.05,.48),(0,-.66,1.16),cb,.015))
    bee,w=make_bee(.3); set_wings(w,.6); bw,w2=make_bee(.3,'rest')
    rg=random.Random(12)
    for i in range(9): o=a(inst(bw,(rg.uniform(-.32,.32),-.72,rg.uniform(.98,1.34)),(math.pi/2,rg.uniform(0,6),0),.055))
    pts=[(rg.uniform(-2.4,1.8),rg.uniform(-2.0,.6),rg.uniform(1.0,2.9)) for _ in range(40)]
    pts=[q for q in pts if not(-2.3<q[0]<-.75 and q[2]<2.55)][:12]
    for q in pts: inst(bee,q,(.1,-.1,rg.uniform(0,6)),.07)
    def state(i,N): cam((-1.9,-6.9,1.75),(-.6,0,1.28),44,1.6,(-1.1,-.6,1.4))
if mode=='still': 
    s.cycles.samples=int(os.environ.get('SMP','36')); state(0,60); set_ = 0; render(O+f'{which}.jpg')
else:
    N,a_,b_=map(int,A); os.makedirs(O+which,exist_ok=True)
    for i in range(a_,b_): state(i,N); render(O+f'{which}/{i:03d}.jpg')

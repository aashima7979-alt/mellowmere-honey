from lib import *
def meadow(night=False,snow=False,seed=11,dens=1.0,clear=1.5,ext=9):
    rg=random.Random(seed); src=bpy.data.collections.new('src')
    gc=['#6fae3c','#8cc44a','#5a9a3a'] if not snow else ['#cfdcec','#e8f0fa','#b9cbe2']
    def hgt(x,y):
        d=math.hypot(x,y); k=min(1,max(0,(d-2.2)/4))
        return k*(.28*noise.noise(Vector((x*.22,y*.22,3)))*2)+ .02*noise.noise(Vector((x,y,1)))
    # ground
    n=90; S=34; v=[];f=[]
    for j in range(n+1):
        for i in range(n+1):
            x=(i/n-.5)*S;y=(j/n-.5)*S+6; far=max(0,(y-7)/16)
            v.append((x,y,hgt(x,y)+far*far*2.4+far*.8*noise.noise(Vector((x*.13,y*.13,7)))))
    for j in range(n):
        for i in range(n): a=j*(n+1)+i; f.append((a,a+1,a+n+2,a+n+1))
    mesh('ground',v,f,mat('ground','#5f9c36' if not snow else '#eaf2fc',.95,noise_amt=.18,noise_scale=1.5,bump=.4,bump_scale=9))
    def gz(x,y):
        far=max(0,(y-7)/16); return hgt(x,y)+far*far*2.4+far*.8*noise.noise(Vector((x*.13,y*.13,7)))
    # tufts
    tufts=[]
    if not snow:
        for k in range(9):
            v=[];f=[]
            for b in range(16):
                a=rg.uniform(0,6.28);r=rg.uniform(0,.13);x,y=r*math.cos(a),r*math.sin(a);L=rg.uniform(.12,.3);le=rg.uniform(.02,.12);w=rg.uniform(.007,.012);t=a+1.57
                q=len(v)
                for u in (0,.45,.8): 
                    ww=w*(1-u*.7); cx=x+math.cos(a)*le*u*u;cy=y+math.sin(a)*le*u*u
                    v+=[(cx-math.cos(t)*ww,cy-math.sin(t)*ww,L*u),(cx+math.cos(t)*ww,cy+math.sin(t)*ww,L*u)]
                v.append((x+math.cos(a)*le,y+math.sin(a)*le,L)); f+=[(q,q+1,q+3,q+2),(q+2,q+3,q+5,q+4),(q+4,q+5,q+6)]
            o=mesh('tuft',v,f,mat('gr%d'%k,gc[k%3],.7,noise_amt=.1),True,src); tufts.append(o)
        N=int(9000*dens)
        for _ in range(N):
            y=rg.uniform(-5.5,ext); x=rg.uniform(-7.5,7.5)*(1+.05*max(0,y)); 
            if abs(x)<.98 and -.75<y<.85: continue
            dup(rg.choice(tufts),(x,y,gz(x,y)-.01),(rg.uniform(-.1,.1),rg.uniform(-.1,.1),rg.uniform(0,6.28)),rg.uniform(.7,1.5)*(1+.05*max(0,y)))
    # flowers
    st=mat('stem','#5c9437',.7)
    def flower(kind,pc,cc):
        c=bpy.data.collections.new('fl'+kind+pc); H=.42
        tube('s',[(0,0,0),(.02,.01,H*.5),(0,0,H)],.007,st,c,res=1)
        pm=mat('pet'+pc,pc,.6,noise_amt=.05)
        if kind=='daisy':
            for i in range(13):
                a=2*math.pi*i/13; o=ellipsoid('p',(.05,.017,.005),(math.cos(a)*.058,math.sin(a)*.058,H),pm,c,10,6); o.rotation_euler=(0,-.2,a)
            ellipsoid('c',(.026,.026,.016),(0,0,H+.004),mat('ce'+pc,cc,.9,bump=.6,bump_scale=90),c,14,8)
        elif kind=='lav':
            for i in range(26):
                z=H*.55+i*.0085; a=i*2.4; r=.018*(1.15-i/30); ellipsoid('p',(.012,.009,.013),(math.cos(a)*r,math.sin(a)*r,z),pm,c,8,6)
        elif kind=='clover':
            for i in range(60):
                t=math.acos(1-1.7*(i+.5)/60);a=i*2.4; r=.036; o=ellipsoid('p',(.015,.006,.006),(math.sin(t)*math.cos(a)*r,math.sin(t)*math.sin(a)*r,H+math.cos(t)*r),pm,c,7,5); o.rotation_euler=(0,-(math.pi/2-t),a)
        elif kind=='poppy':
            for i in range(5):
                a=2*math.pi*i/5; o=ellipsoid('p',(.045,.042,.012),(math.cos(a)*.036,math.sin(a)*.036,H+.014),pm,c,14,8); o.rotation_euler=(0,-.65,a)
            ellipsoid('c',(.015,.015,.014),(0,0,H+.008),mat('ce'+pc,cc,.8),c,10,8)
        return c
    fl=[]
    if not snow:
        fl=[flower('daisy','#ffffff','#ffc21f')]*4+[flower('lav','#8d6bd1','#fff')]*4+[flower('clover','#ee6f9f','#fff')]*3+[flower('poppy','#ff6a3d','#2a1610')]*2+[flower('daisy','#ffd84a','#c9761a')]*2
        for _ in range(int(620*dens)):
            y=rg.uniform(-4.6,8);x=rg.uniform(-6.5,6.5)
            if abs(x)<1.25 and -3.4<y<1.0: continue
            if noise.noise(Vector((x*.5,y*.5,9)))<-.12: continue
            inst(rg.choice(fl),(x,y,gz(x,y)),(rg.uniform(-.15,.15),rg.uniform(-.15,.15),rg.uniform(0,6.28)),rg.uniform(.75,1.35))
    # trees
    tr=mat('trunk','#7a4a2a',.9)
    cols=['#4f9140','#6aa945','#e58fb0','#87b84c'] if not snow else ['#dfe9f5','#f6faff','#c4d4e8','#e9f1fb']
    trees=[]
    for k,cc in enumerate(cols):
        c=bpy.data.collections.new('tree%d'%k); tube('t',[(0,0,-.2),(.03,0,.6),(0,0,1.3)],[.1,.075,.05],tr,c)
        lm=mat('leaf%d'%k,cc,.9,noise_amt=.16,noise_scale=5,bump=1,bump_scale=11)
        for i in range(9):
            a=i*2.4;r=.42*math.sqrt(i/9); s_=rg.uniform(.36,.52); 
            o=ellipsoid('l',(s_,s_,s_*.88),(math.cos(a)*r,math.sin(a)*r,1.35+.55*(1-i/9)),lm,c,22,14,lambda p:p*(1+.13*noise.noise(p*3.3+Vector((k,i,0)))))
        trees.append(c)
    for (x,y,sc,k) in [(-5.2,6.5,1.3,0),(-3.7,8.2,1.5,2),(-7,8.6,1.8,1),(4.7,7.2,1.35,1),(6.5,8.4,1.7,2),(3.3,10,1.5,0),(8.5,11,2,3),(-1.2,12.5,1.6,1),(-9.5,12,2.1,0),(-5.4,13,1.8,3),(1.6,14,1.8,2),(6,14.5,2,0),(10.5,15,2.2,1),(-2.8,16,2,0),(3.8,17.5,2,1),(-8,17,2.2,2)]:
        inst(trees[k],(x,y,gz(x,y)),(0,0,k*1.3+x),sc)
    return gz,fl,src
WOOD=None
def hive(pal,loc=(0,0,0),rot=0,s=1,detail=True,snow=False):
    """returns dict of part empties (roof, super, excluder, brood, floor)"""
    root=bpy.data.objects.new('hive',None); link(root); root.location=loc; root.rotation_euler=(0,0,rot); root.scale=(s,)*3
    wood=mat('wood','#d9a566',.7,noise_amt=.16,noise_scale=4,bump=.25,bump_scale=22); 
    P={}
    def part(n,z):
        e=bpy.data.objects.new(n,None); link(e); e.parent=root; e.location=(0,0,z); e['z']=z; P[n]=e; return e
    def add(o,e): o.parent=e; return o
    def paint(c): return mat('p'+c,c,.45,noise_amt=.05,noise_scale=3,bump=.12,bump_scale=30,coat=.15)
    def shell(e,w,d,h,m,laps=2):
        t=.07
        for k in range(laps):
            hh=h/laps; z=hh*(k+.5)
            for sy in (-1,1):
                o=add(box('b',(w+.03,t,hh-.006),(0,sy*(d/2-t/2),z),m,.014),e); o.rotation_euler=(sy*.05,0,0)
            for sx in (-1,1):
                o=add(box('b',(t,d-.02,hh-.006),(sx*(w/2-t/2),0,z),m,.014),e); o.rotation_euler=(0,-sx*.05,0)
    def frames(e,h,m_fill,n=8,w=1.2):
        for i in range(n):
            x=-.5+i*(1.0/(n-1))
            add(box('fr',(.045,1.18,.05),(x,0,h-.03),wood,.008),e)
            if detail: add(box('co',(.075,1.02,h-.12),(x,0,h/2-.03),m_fill,.02),e)
    fl=part('floor',.0)
    for sx in (-1,1):
        for sy in (-1,1):
            o=add(box('leg',(.1,.1,.42),(sx*.52,sy*.5,.2),wood,.015),fl); o.rotation_euler=(-sy*.12,sx*.12,0)
    add(box('fb',(1.42,1.42,.09),(0,0,.44),wood,.02),fl); o=add(box('land',(1.0,.4,.045),(0,-.86,.42),paint(pal[3]),.012),fl); o.rotation_euler=(.22,0,0)
    add(box('ent',(.62,.03,.07),(0,-.712,.52),mat('ent','#2a160c',.9),.004),fl)
    wx=mat('hw','#f0a21c',.5,noise_amt=.15,noise_scale=12,bump=1,bump_scale=26); hx=mat('hh','#e2830c',.25,noise_amt=.12,noise_scale=9,coat=.7,bump=1,bump_scale=26)
    br=part('brood',.49); shell(br,1.36,1.36,.72,paint(pal[0]),3); frames(br,.70,wx)
    ex=part('excl',1.22); 
    for sx in (-1,1): add(box('e',(.07,1.36,.03),(sx*.645,0,0),wood,.006),ex); add(box('e',(1.36,.07,.03),(0,sx*.645,0),wood,.006),ex)
    if detail:
        wm=mat('wire','#c9ccd2',.25,metal=1)
        for i in range(24): x=-.58+i*1.16/23; add(tube('w',[(x,-.62,0),(x,0,0),(x,.62,0)],.007,wm,res=1),ex)
    su=part('super',1.25); shell(su,1.36,1.36,.46,paint(pal[1]),2); frames(su,.44,hx)
    ro=part('roof',1.72); rm=paint(pal[2])
    add(box('rb',(1.46,1.46,.12),(0,0,.05),paint(pal[3]),.02),ro)
    v=[(-.68,-.66,.1),(.68,-.66,.1),(0,-.66,.52),(-.68,.66,.1),(.68,.66,.1),(0,.66,.52)]; add(mesh('g',v,[(0,1,2),(5,4,3),(0,3,4,1)],paint(pal[3]),False),ro)
    for sx in (-1,1):
        for k in range(4):
            u=(k+.5)/4; x=sx*lerp(.80,.06,u); z=lerp(.075,.525,u); o=add(box('sh',(.29,1.62,.035),(x,0,z),rm,.01),ro); o.rotation_euler=(0,sx*(math.atan2(.45,.74)-.07),0)
    add(box('ridge',(.12,1.64,.05),(0,0,.575),rm,.02),ro)
    if snow:
        sm=mat('snow','#f4f9ff',.8,bump=.3,bump_scale=8)
        for sx in (-1,1):
            o=add(ellipsoid('sn',(.50,.84,.10),(sx*.40,0,.40),sm,None,40,24,lambda p:p*(1+.08*noise.noise(p*4))),ro); o.rotation_euler=(0,sx*.55,0)
        add(ellipsoid('sn',(.2,.83,.1),(0,0,.62),sm),ro); add(ellipsoid('sn',(.48,.17,.05),(0,-.88,.46),sm),fl)
    return P
PAL=[('#ffd34d','#ffffff','#e8638f','#fff3d6'),('#7cc3ea','#fff3d6','#f29b38','#ffffff'),('#f48fb1','#ffe9a8','#4e9fce','#ffffff'),('#fff3d6','#8fd0b0','#e8638f','#ffd34d')]

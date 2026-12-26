from lib import *
import numpy as np
mode,A=args(); V=os.environ.get('VAR',''); CYC={'':'#74c3f5','1':'#74c3f5','2':'#f58fb4','3':'#b79be8'}[V]; HC={'':'#f79400','1':'#f79400','2':'#ffc93a','3':'#9c4206'}[V]; HE={'':.1,'1':.1,'2':.2,'3':.1}[V]; HT={'':.75,'1':.75,'2':.5,'3':.6}[V]; s=reset(1152,648,int(os.environ.get('SMP','24'))); s.view_settings.exposure=.5
s.cycles.max_bounces=9; s.cycles.transmission_bounces=9; s.cycles.diffuse_bounces=2; s.cycles.glossy_bounces=3
sky('#bfe4fb','#eaf7ff',.75)
# cyclorama
v=[];f=[];n=24
prof=[(-9,0),(3.0,0)]+[(3.0+2.2*math.sin(a*math.pi/2/10),2.2-2.2*math.cos(a*math.pi/2/10)) for a in range(1,11)]+[(5.2,14)]
for y,z in prof: v+=[(-20,y,z),(20,y,z)]
mesh('cyc',v,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(prof)-1)],mat('cyc',CYC,.9))
glass=mat('glass','#ffffff',.0,trans=1,ior=1.45,shadow='#f3fbff')
honey=mat('honey',HC,.02,trans=HT,ior=1.3,emit=HE,shadow='#ffc95c')
cork=mat('cork','#d9a26a',.85,noise_amt=.25,noise_scale=14,bump=.6,bump_scale=30)
Rj=.92; Hj=2.1
def arc(cx,cz,r,a0,a1,k): return [(cx+r*math.cos(math.radians(lerp(a0,a1,i/k))),cz+r*math.sin(math.radians(lerp(a0,a1,i/k)))) for i in range(k+1)]
outer=[(0,.0),(.70,0)]+arc(.74,.18,.18,-90,0,8)+[(Rj,.6),(Rj,1.2)]+arc(.70,1.62,.22,0,75,8)+[(.72,1.9),(.72,1.96)]+arc(.72,2.02,.05,-60,90,6)+[(.68,2.10)]
inner=arc(.66,2.05,.04,90,180,4)+[(.63,1.92)]+list(reversed(arc(.64,1.60,.2,0,75,8)))+[(.845,1.2),(.845,.6)]+list(reversed(arc(.68,.25,.165,-90,0,8)))+[(0,.085)]
lathe('jar',outer+inner,glass,96)
def rin(z): # inner radius slightly enlarged
    if z<.25: return .68+.172*math.sqrt(max(0,1-((.25-z)/.165)**2)) if z>.085 else .68
    if z<1.6: return .852
    if z<1.79: return .65+.2*math.sqrt(max(0,1-((z-1.6)/.21)**2))
    return .64
hob=None
def honeybody(top,mound,t):
    global hob
    if hob: 
        me=hob.data; bpy.data.objects.remove(hob); bpy.data.meshes.remove(me)
    pr=[(0,.088),(.4,.088),(.66,.088)]+[(rin(z),z) for z in np.linspace(.1,.25,8)]
    k=max(2,int((top-.25)/.06)) if top>.27 else 0
    pr=[p for p in pr if p[1]<top]
    if k: pr+=[(rin(z),z) for z in np.linspace(.27,top,k)]
    rt=rin(top)
    for i in range(1,15):
        u=1-i/14; r=rt*u; z=top-.02*(1-u**6)+mound*math.exp(-(r/.13)**2)*(.8+.0*r)+mound*.10*math.sin(r*46-t*70)*math.exp(-(r/.24)**2)
        pr.append((r,z))
    hob=lathe('hon',pr,honey,72)
sob=None
def stream(z0,z1,rad,t):
    global sob
    if sob:
        d=sob.data; bpy.data.objects.remove(sob); bpy.data.curves.remove(d); sob=None
    if z1-z0<.03 or rad<.004: return
    pts=[];r=[]
    for i in range(50):
        u=i/49; z=lerp(z0,z1,u); w=.018*(1-u)**3
        pts.append((w*math.cos(t*60+u*9),w*math.sin(t*60+u*9),z)); r.append(rad*(.72+.9*u**2.4)*(1+.9*math.exp(-(z-z0)/.05)*(1 if rad>.03 else .2)))
    sob=tube('str',pts,r,honey,res=8)
# lid
lid=bpy.data.objects.new('lid',None); link(lid)
o=lathe('lid',[(0,-.12),(.60,-.12),(.625,.06),(.80,.06)]+arc(.80,.11,.05,-90,90,6)+[(.80,.30)]+arc(.74,.30,.06,0,90,5)+[(0,.36)],cork,72); o.parent=lid
# label (curved)
from PIL import Image,ImageDraw,ImageFont
lab=os.path.expanduser('./out/label%s.png'%(V if V in '23' else ''))
m=mat('label','#fff7e3',.6); nt=m.node_tree; im=nt.nodes.new('ShaderNodeTexImage'); im.image=bpy.data.images.load(lab); nt.links.new(im.outputs[0],nt.nodes['Principled BSDF'].inputs['Base Color'])
W=60; ang=math.radians(82); v=[];f=[]
for i in range(W+1):
    a=-math.pi/2-ang/2+ang*i/W
    for z in (.42,1.36): v.append(((Rj+.006)*math.cos(a),(Rj+.006)*math.sin(a),z))
for i in range(W): f.append((2*i,2*i+2,2*i+3,2*i+1))
lb=mesh('label',v,f,m); uv=lb.data.uv_layers.new(name='u')
for p in lb.data.polygons:
    for li in p.loop_indices:
        vi=lb.data.loops[li].vertex_index; uv.data[li].uv=((vi//2)/W,vi%2)
# props: comb chunk + daisies + dipper
wax=mat('wax','#f6ab22',.4,noise_amt=.1,coat=.3); hc=mat('hc','#f08c0a',.05,coat=.8,emit=.1)
chunk=bpy.data.objects.new('ch',None); link(chunk); chunk.location=(1.95,.35,.0); chunk.rotation_euler=(0,0,-.35)
for j in range(6):
    for i in range(8):
        x=(i+(j%2)*.5)*.21-.8; y=j*.182-.45
        if (i==7 and j%2): continue
        for (rr,z,mm) in ((.121,.42,wax),):
            v=[];f=[]
            for (r_,zz) in ((.121,0),(.121,.42),(.100,.43),(.096,.36)):
                for q in range(6): a=math.pi/6+q*math.pi/3; v.append((x+r_*math.cos(a),y+r_*math.sin(a),zz))
            for r0 in range(3):
                for q in range(6): f.append((r0*6+q,r0*6+(q+1)%6,(r0+1)*6+(q+1)%6,(r0+1)*6+q))
            mesh('cw',v,f,wax,False).parent=chunk
            mesh('ch',[(x+.1*math.cos(math.pi/6+q*math.pi/3),y+.1*math.sin(math.pi/6+q*math.pi/3),.385) for q in range(6)],[tuple(range(6))],hc,False).parent=chunk
st=mat('stem','#6fa53f',.7); pm=mat('pet','#ffffff',.6); ce=mat('cen','#ffbe1c',.9,bump=.6,bump_scale=60)
def daisy(loc,rot,sc,pmm=pm):
    e=bpy.data.objects.new('d',None); link(e); e.location=loc; e.rotation_euler=rot; e.scale=(sc,)*3
    for i in range(15):
        a=2*math.pi*i/15; o=ellipsoid('p',(.2,.065,.016),(math.cos(a)*.23,math.sin(a)*.23,0),pmm,None,14,8); o.rotation_euler=(0,-.18,a); o.parent=e
    o=ellipsoid('c',(.1,.1,.06),(0,0,.02),ce,None,20,12); o.parent=e
    o=tube('s',[(0,0,0),(.1,.05,-.6),(.05,0,-1.4)],.022,st); o.parent=e
pk=mat('petp','#f07ba6',.6)
daisy((-1.75,-.15,.12),(.95,.3,.6),.95); daisy((-2.35,.55,.16),(.8,-.35,2.6),1.1,pk); daisy((-1.35,-.75,.08),(1.1,-.2,4.1),.7,pk); daisy((1.25,-1.0,.08),(1.0,.2,1.9),.65)
bee,w=make_bee(1.0); b1=inst(bee,(0,0,0),s=.2); b2=inst(bee,(2.0,.2,.555),(0,0,2.4),.17)
sun((46,14,-38),3.4,'#fff0d2',5); area((-4,-3,5),(0,0,1),3,260,'#ffffff'); area((3.5,3.4,3),(0,0,1),2.4,260,'#ffe2a0')
def state(t):
    set_wings(w,t*300)
    fill=seg(t,.10,.74); top=lerp(.10,1.74,min(1,max(0,(t-.09)/.62)))
    pour=t<.76; tip=lerp(4.6,.1,ease(t/.10)) if t<.10 else top
    m=.10*seg(t,.1,.16)*(1-seg(t,.72,.80))
    if t>.09: honeybody(top,m,t)
    zt=6.0 if t<.70 else lerp(6.0,top,seg(t,.70,.80)**1.4)
    stream(tip+m*.5,zt,.055*(1-.75*seg(t,.66,.8)),t)
    d=seg(t,.78,.93); lid.location=(lerp(1.1,0,d),0,lerp(4.4,2.1,d)); lid.rotation_euler=(0,lerp(.7,0,d),0); 
    q=path([(0,(-2.6,.4,2.5)),(.4,(-1.7,-1.1,2.2)),(.75,(1.4,-1.3,2.45)),(1,(1.75,-.5,2.15))],t)
    b1.location=q; b1.rotation_euler=(.1,-.12,path([(0,(-.5,)),(.4,(.1,)),(.75,(.5,)),(1,(2.6,))],t)[0])
    c=path([(0,(.5,-6.6,3.2)),(.5,(-.6,-6.9,2.2)),(1,(-.3,-8.1,1.85))],t)
    cam(c,path([(0,(-.9,0,1.25)),(1,(-1.25,0,1.32))],t),44,1.6,(0,-.9,1))
if mode=='prod':
    state(1); s.render.resolution_x=800; s.render.resolution_y=960; s.cycles.samples=int(os.environ.get('SMP','40')); chunk.location=(1.5,1.6,0)
    b1.location=(1.05,-.7,2.75); b1.rotation_euler=(.1,-.1,2.7); cam((0,-8.2,2.0),(0,0,1.38),62,2,(0,-.9,1)); render(f'./out/prod{V}.jpg')
elif mode=='test':
    s.render.resolution_percentage=int(os.environ.get('PCT','50'))
    for t in A: state(t); render(f'./out/t_jar_{t}.jpg')
else:
    N,a,b=map(int,A)
    for i in range(a,b): state(i/(N-1)); render(f'./out/jar/{i:03d}.jpg')

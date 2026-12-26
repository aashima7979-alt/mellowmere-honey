import bpy, math, random, sys, os, time
from mathutils import Vector, Matrix, Euler, noise
R=random.Random(7)
def hexc(h,a=1):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    return tuple((x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4) for x in c)+(a,)
def reset(w=1280,h=720,samples=40,look='AgX - Punchy'):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene; s.render.engine='CYCLES'; c=s.cycles
    c.samples=samples; c.use_adaptive_sampling=True; c.adaptive_threshold=.03
    c.use_denoising=True; c.max_bounces=8; c.transmission_bounces=8; c.transparent_max_bounces=12; c.diffuse_bounces=3; c.glossy_bounces=3
    c.caustics_reflective=False; c.caustics_refractive=False; c.sample_clamp_indirect=4
    s.render.use_persistent_data=True
    s.render.resolution_x=w; s.render.resolution_y=h; s.render.image_settings.file_format='JPEG'; s.render.image_settings.quality=95
    s.view_settings.view_transform='AgX'
    try: s.view_settings.look=look
    except Exception as e: print('look',e)
    return s
def mat(name,col,rough=.6,sss=0,metal=0,trans=0,ior=1.45,emit=0,coat=0,sheen=0,noise_amt=0,noise_scale=6,bump=0,bump_scale=40,shadow=None,alpha=1,sssr=(1,.5,.2),sscale=.05):
    m=bpy.data.materials.new(name); m.use_nodes=True; n=m.node_tree.nodes; l=m.node_tree.links
    b=n.get('Principled BSDF'); I=b.inputs; c=hexc(col) if isinstance(col,str) else col
    I['Base Color'].default_value=c; I['Roughness'].default_value=rough; I['Metallic'].default_value=metal
    I['Transmission Weight'].default_value=trans; I['IOR'].default_value=ior; I['Coat Weight'].default_value=coat; I['Sheen Weight'].default_value=sheen
    I['Subsurface Weight'].default_value=sss; I['Subsurface Radius'].default_value=sssr; I['Subsurface Scale'].default_value=sscale; I['Alpha'].default_value=alpha
    if emit: I['Emission Color'].default_value=c; I['Emission Strength'].default_value=emit
    if noise_amt or bump:
        tc=n.new('ShaderNodeTexCoord')
    if noise_amt:
        t=n.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=noise_scale; t.inputs['Detail'].default_value=4
        l.new(tc.outputs['Object'],t.inputs['Vector'])
        h=n.new('ShaderNodeHueSaturation'); h.inputs['Color'].default_value=c
        mr=n.new('ShaderNodeMapRange'); mr.inputs[1].default_value=.3; mr.inputs[2].default_value=.7; mr.inputs[3].default_value=1-noise_amt; mr.inputs[4].default_value=1+noise_amt
        l.new(t.outputs[0],mr.inputs[0]); l.new(mr.outputs[0],h.inputs['Value']); l.new(h.outputs[0],I['Base Color'])
    if bump:
        t=n.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=bump_scale; t.inputs['Detail'].default_value=5
        l.new(tc.outputs['Object'],t.inputs['Vector'])
        bp=n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=bump; bp.inputs['Distance'].default_value=.02
        l.new(t.outputs[0],bp.inputs['Height']); l.new(bp.outputs[0],I['Normal'])
    if shadow:
        out=n.get('Material Output'); mx=n.new('ShaderNodeMixShader'); lp=n.new('ShaderNodeLightPath'); tr=n.new('ShaderNodeBsdfTransparent'); tr.inputs[0].default_value=hexc(shadow)
        l.new(lp.outputs['Is Shadow Ray'],mx.inputs[0]); l.new(b.outputs[0],mx.inputs[1]); l.new(tr.outputs[0],mx.inputs[2]); l.new(mx.outputs[0],out.inputs[0])
    return m
def link(o,col=None):
    (col or bpy.context.scene.collection).objects.link(o); return o
def mesh(name,v,f,m=None,smooth=True,col=None):
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(x) for x in v],[],f); me.update()
    if smooth: me.shade_smooth()
    o=bpy.data.objects.new(name,me)
    if m: me.materials.append(m)
    return link(o,col)
def box(name,size,loc,m,bev=.02,col=None,seg=2):
    x,y,z=[s/2 for s in size]
    v=[(-x,-y,-z),(x,-y,-z),(x,y,-z),(-x,y,-z),(-x,-y,z),(x,-y,z),(x,y,z),(-x,y,z)]
    o=mesh(name,v,[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m,False,col)
    o.location=loc
    if bev:
        b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=seg; o.data.shade_smooth()
        b.harden_normals=True
    return o
def lathe(name,prof,m,seg=48,col=None,smooth=True):
    v=[];f=[]
    for r,z in prof:
        for i in range(seg):
            a=2*math.pi*i/seg; v.append((r*math.cos(a),r*math.sin(a),z))
    for j in range(len(prof)-1):
        for i in range(seg):
            k=(i+1)%seg; f.append((j*seg+i,j*seg+k,(j+1)*seg+k,(j+1)*seg+i))
    return mesh(name,v,f,m,smooth,col)
def ellipsoid(name,r,loc,m,col=None,seg=40,rings=24,fn=None):
    v=[];f=[]
    for j in range(rings+1):
        t=math.pi*j/rings
        for i in range(seg):
            a=2*math.pi*i/seg
            p=Vector((math.cos(t),math.sin(t)*math.cos(a),math.sin(t)*math.sin(a)))
            if fn: p=fn(p)
            v.append((p.x*r[0],p.y*r[1],p.z*r[2]))
    for j in range(rings):
        for i in range(seg):
            k=(i+1)%seg; f.append((j*seg+i,(j+1)*seg+i,(j+1)*seg+k,j*seg+k))
    o=mesh(name,v,f,m,True,col); o.location=loc; return o
def tube(name,pts,rad,m,col=None,cyc=False,res=4):
    c=bpy.data.curves.new(name,'CURVE'); c.dimensions='3D'; c.bevel_depth=1; c.bevel_resolution=res; c.use_fill_caps=True
    s=c.splines.new('BEZIER' if len(pts)<40 else 'POLY')
    if s.type=='BEZIER':
        s.bezier_points.add(len(pts)-1)
        for i,p in enumerate(pts):
            b=s.bezier_points[i]; b.co=p; b.handle_left_type=b.handle_right_type='AUTO'; b.radius=rad[i] if isinstance(rad,(list,tuple)) else rad
    else:
        s.points.add(len(pts)-1)
        for i,p in enumerate(pts): s.points[i].co=(*p,1); s.points[i].radius=rad[i] if isinstance(rad,(list,tuple)) else rad
        s.use_smooth=True
    if m: c.materials.append(m)
    return link(bpy.data.objects.new(name,c),col)
def inst(coll,loc,rot=(0,0,0),s=1,col=None):
    o=bpy.data.objects.new('i_'+coll.name,None); o.instance_type='COLLECTION'; o.instance_collection=coll
    o.location=loc; o.rotation_euler=rot; o.scale=(s,s,s) if not isinstance(s,tuple) else s; return link(o,col)
def dup(o,loc,rot=(0,0,0),s=1,col=None):
    n=bpy.data.objects.new(o.name,o.data); n.location=loc; n.rotation_euler=rot; n.scale=(s,s,s) if not isinstance(s,tuple) else s; return link(n,col)
def cam(loc,tgt,lens=50,f=None,focus=None):
    s=bpy.context.scene
    if not s.camera:
        c=bpy.data.cameras.new('c'); s.camera=link(bpy.data.objects.new('c',c))
    o=s.camera; o.data.lens=lens; o.location=loc; d=Vector(tgt)-Vector(loc); o.rotation_euler=d.to_track_quat('-Z','Y').to_euler()
    if f: 
        o.data.dof.use_dof=True; o.data.dof.aperture_fstop=f; o.data.dof.focus_distance=(Vector(focus or tgt)-Vector(loc)).length
    return o
def sun(rot,power,col='#ffe2b0',angle=2):
    l=bpy.data.lights.new('sun','SUN'); l.energy=power; l.color=hexc(col)[:3]; l.angle=math.radians(angle); o=link(bpy.data.objects.new('sun',l)); o.rotation_euler=[math.radians(a) for a in rot]; return o
def area(loc,tgt,size,power,col='#ffffff'):
    l=bpy.data.lights.new('area','AREA'); l.energy=power; l.size=size; l.color=hexc(col)[:3]; o=link(bpy.data.objects.new('area',l)); o.location=loc
    o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); o.visible_camera=False; return o
def sky(bottom,top,strength=1,mid=None):
    w=bpy.data.worlds.new('w'); bpy.context.scene.world=w; w.use_nodes=True; n=w.node_tree.nodes; l=w.node_tree.links
    bg=n.get('Background') or n.new('ShaderNodeBackground'); out=n.get('World Output') or n.new('ShaderNodeOutputWorld'); l.new(bg.outputs[0],out.inputs[0])
    tc=n.new('ShaderNodeTexCoord'); sp=n.new('ShaderNodeSeparateXYZ'); r=n.new('ShaderNodeValToRGB')
    l.new(tc.outputs['Generated'],sp.inputs[0]); l.new(sp.outputs[2],r.inputs[0]); l.new(r.outputs[0],bg.inputs[0])
    r.color_ramp.elements[0].color=hexc(bottom); r.color_ramp.elements[1].color=hexc(top); r.color_ramp.elements[1].position=.55
    if mid: e=r.color_ramp.elements.new(.16); e.color=hexc(mid)
    bg.inputs[1].default_value=strength
def ease(x): x=max(0,min(1,x)); return x*x*(3-2*x)
def seg(t,a,b): return ease((t-a)/(b-a))
def lerp(a,b,t): return a+(b-a)*t
def vlerp(a,b,t): return tuple(lerp(x,y,t) for x,y in zip(a,b))
def path(keys,t):
    # catmull-rom over (time, tuple)
    if t<=keys[0][0]: return keys[0][1]
    if t>=keys[-1][0]: return keys[-1][1]
    for i in range(len(keys)-1):
        if keys[i][0]<=t<=keys[i+1][0]:
            t0,p1=keys[i]; t1,p2=keys[i+1]; p0=keys[max(0,i-1)][1]; p3=keys[min(len(keys)-1,i+2)][1]; u=(t-t0)/(t1-t0)
            return tuple(.5*((2*b)+(-a+c)*u+(2*a-5*b+4*c-d)*u*u+(-a+3*b-3*c+d)*u**3) for a,b,c,d in zip(p0,p1,p2,p3))
# ---------- bee ----------
def fur(name,center,r,m,col,n,length,w,rng,keep=None,fn=None):
    v=[];f=[]
    for _ in range(n):
        d=Vector((rng.gauss(0,1),rng.gauss(0,1),rng.gauss(0,1))).normalized()
        if keep and not keep(d): continue
        q=fn(d.copy()) if fn else d
        p=Vector((q.x*r[0],q.y*r[1],q.z*r[2])); nn=Vector((d.x/r[0],d.y/r[1],d.z/r[2])).normalized()
        lay=(nn+Vector((-.45,0,-.12))+Vector((rng.uniform(-.3,.3),rng.uniform(-.3,.3),rng.uniform(-.3,.3)))).normalized()
        L=length*rng.uniform(.6,1.15); s=nn.cross(Vector((rng.random(),rng.random(),rng.random()))).normalized()*w
        a=p*.985; b=a+nn*L*.5+lay*L*.15; c=a+nn*L*.62+lay*L*.55; k=len(v)
        v+= [a-s,a+s,b+s*.7,b-s*.7,c]; f+=[(k,k+1,k+2,k+3),(k+3,k+2,k+4)]
    o=mesh(name,v,f,m,True,col); o.location=center; return o
def make_bee(furry=1.0,name='bee',spread=False):
    """returns collection, wings list. +X forward, ~2.3 long"""
    rng=random.Random(3); col=bpy.data.collections.new(name)
    dark=mat('bdark','#24150c',.38,coat=.3,sheen=.3); eye=mat('beye','#120a08',.08,coat=1)
    gold=mat('bfurg','#eba02a',.85,sheen=.4); pale=mat('bfurp','#f6cf7a',.85); brown=mat('bfurb','#3a2210',.85)
    # abdomen striped
    ab=mat('babd','#e79a1e',.38,coat=.25,sss=.15); n=ab.node_tree.nodes; l=ab.node_tree.links; b=n['Principled BSDF']
    tc=n.new('ShaderNodeTexCoord'); sp=n.new('ShaderNodeSeparateXYZ'); mp=n.new('ShaderNodeMapRange'); cr=n.new('ShaderNodeValToRGB')
    mp.inputs[1].default_value=-.95; mp.inputs[2].default_value=.95
    l.new(tc.outputs['Object'],sp.inputs[0]); l.new(sp.outputs[0],mp.inputs[0]); l.new(mp.outputs[0],cr.inputs[0]); l.new(cr.outputs[0],b.inputs['Base Color'])
    E=cr.color_ramp.elements; am=hexc('#f0a52a'); dk=hexc('#22130b')
    E[0].position=0; E[0].color=dk; E[1].position=1; E[1].color=am
    for p,c in [(.14,dk),(.17,am),(.27,am),(.30,dk),(.42,dk),(.45,am),(.56,am),(.59,dk),(.70,dk),(.73,am)]:
        e=E.new(p); e.color=c
    def abf(p):
        k=1-.38*max(0,-p.x)**2; s=1+.035*math.sin(p.x*17); return Vector((p.x,p.y*k*s,p.z*k*s))
    A=ellipsoid('abd',(.92,.5,.47),(-.98,0,-.08),ab,col,48,64,abf); A.rotation_euler=(0,math.radians(-13),0)
    ellipsoid('tho',(.52,.5,.48),(.12,0,.06),dark,col)
    ellipsoid('head',(.29,.37,.36),(.74,0,-.02),dark,col)
    for s in (-1,1):
        e=ellipsoid('eye',(.15,.13,.24),(.8,s*.26,.05),eye,col,24,16); e.rotation_euler=(s*.25,-.25,s*.35)
        tube('ant',[(.95,s*.1,.18),(1.15,s*.2,.42),(1.42,s*.36,.34)],[.028,.024,.03],dark,col)
        for k,(x,bx,fx) in enumerate([(.36,.55,.72),(.12,.1,.1),(-.12,-.42,-.72)]):
            tube('leg',[(x,s*.32,-.3),(bx,s*.74,-.18),(lerp(bx,fx,.6),s*.86,-.56),(fx,s*.95,-.78)],[.06,.06,.055 if k<2 else .085,.025],dark,col)
        if furry:  # pollen baskets
            ellipsoid('pollen',(.15,.1,.17),(-.6,s*.88,-.48),mat('pol','#ffb81c',.95,bump=.6,bump_scale=30),col,20,14)
    if furry:
        N=lambda x:int(x*furry)
        fur('f1',(.12,0,.06),(.52,.5,.48),gold,col,N(9000),.2,.0042,rng)
        fur('f2',(.12,0,.06),(.52,.5,.48),pale,col,N(3000),.24,.004,rng)
        fur('f3',(.74,0,-.02),(.29,.37,.36),pale,col,N(2400),.11,.0035,rng,lambda d:abs(d.y)<.62)
        o=fur('f4',(-.98,0,-.08),(.92,.5,.47),pale,col,N(5000),.09,.0035,rng,lambda d:True,abf); o.rotation_euler=(0,math.radians(-13),0)
        o=fur('f5',(-.98,0,-.08),(.92,.5,.47),gold,col,N(2200),.17,.004,rng,lambda d:d.x>.45,abf); o.rotation_euler=(0,math.radians(-13),0)
    wm=mat('wing','#fff3dc',.12,trans=.0,coat=.6,alpha=.32); vm=mat('vein','#6b4318',.5,alpha=.75)
    wings=[]
    for s in (-1,1):
        for (L,W,x,sw) in ((1.55,.5,.2,math.radians(28)),(1.0,.36,-.06,math.radians(48))):
            out=[]
            K=28
            for i in range(K):
                a=2*math.pi*i/K; u=(1-math.cos(a))/2; w=math.sin(a)*W*.5*(u**.45)*(1.25-.35*u)
                out.append((-w-.12*u*0,s*u*L,.03*math.sin(u*9)))
            e=bpy.data.objects.new('wingpiv',None); link(e,col); e.location=(x,s*.24,.42)
            o=mesh('wing',out,[tuple(range(K))],wm,True,col); o.parent=e
            vv=[tube('v',[(p[0]*.99,p[1],p[2]) for p in out]+[(out[0][0],out[0][1],out[0][2])],.008,vm,col,res=1)]
            for dx in (-.28,.02,.26): vv.append(tube('v',[(0,0,0),(dx*W*.8,s*L*.45,.02),(dx*W*1.1,s*L*.86,.02)],.0055,vm,col,res=1))
            for q in vv: q.parent=e
            e['s']=s; e['sw']=sw; wings.append(e)
    set_wings(wings,0,rest=True)
    return col,wings
def set_wings(wings,ph,rest=False):
    for e in wings:
        s=e['s']; sw=e['sw']
        if rest: e.rotation_euler=(s*.16,-.12,s*(sw+math.radians(26)))
        else: e.rotation_euler=(s*(.25+.75*math.sin(ph)),.25*math.cos(ph),s*sw*.55)
def render(path_):
    s=bpy.context.scene; s.render.filepath=path_; t=time.time(); bpy.ops.render.render(write_still=True); print('FRAME',path_,round(time.time()-t,1),flush=True)
def args():
    a=sys.argv[1:]; mode=a[0] if a else 'test'; return mode,[float(x) for x in a[1:]]

import sys,re
src=open('./blend/hivefilm.py').read().split("if mode=='test'")[0].replace("gz,fl,_=meadow()","gz=lambda x,y:0")
sys.argv=['x','p']; sys.path.insert(0,'./blend'); exec(src)
from bpy_extras.object_utils import world_to_camera_view as W
import json; out=[]
P=[('roof',(.55,-.5,.25)),('super',(.5,-.69,.22)),('excl',(.5,-.66,0)),('brood',(.5,-.69,.36)),('floor',(.35,-.95,.44))]
for i in range(72):
    state(i/71); bpy.context.view_layer.update(); r=[]
    for n,p in P:
        q=W(s,s.camera,H[n].matrix_world@Vector(p)); r+=[round(q.x,4),round(1-q.y,4)]
    out.append(r)
json.dump(out,open('./out/proj.json','w')); print(out[0],out[56],out[71])

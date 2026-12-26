from PIL import Image,ImageDraw,ImageFont
import math
D='./dl/'
for name,bg,band,sub in [('label','#fff6df','#e8638f','Valley wildflower'),('label2','#fff6df','#4e9fce','Lime blossom'),('label3','#fff6df','#7a55c7','Heather moor')]:
    W,H=1325,940; im=Image.new('RGB',(W,H),bg); d=ImageDraw.Draw(im)
    d.rectangle((0,H-250,W,H),fill=band); d.rectangle((0,0,W,26),fill=band)
    def ct(y,t,f,s,c): 
        F=ImageFont.truetype(D+f,s); w=d.textlength(t,font=F); d.text((W/2-w/2,y),t,font=F,fill=c)
    def hx(x,y,r,c): d.polygon([(x+r*math.sin(i*math.pi/3),y+r*math.cos(i*math.pi/3)) for i in range(6)],fill=c)
    r=54
    for k,(x,y) in enumerate([(-1,0),(0,0),(1,0),(-.5,.866),(.5,.866)]): hx(W/2+x*r*1.85,125+y*r*1.85,r*.97,['#ffc92e','#f29b1d','#ffc92e','#f29b1d','#ffc92e'][k])
    ct(300,'Mellowmere','f1.ttf',205,'#3a1a0e'); ct(560,'raw honey, gently taken','f3.ttf',58,'#3a1a0e')
    ct(H-205,sub,'f1.ttf',100,'#fff6df'); ct(H-85,'340 g   sample label','f3.ttf',46,'#fff6df')
    im.save(f'./out/{name}.png')

import sys; sys.path.insert(0,'/home/user/gen')
from render import render
O='/home/user/proto3/img/'
W,H=1200,900
def wave(x0,y0,x1,amp,n=6,z=0):
    import math
    return [(x0+(x1-x0)*i/(n-1), y0+amp*math.sin(i*1.3), z) for i in range(n)]
# AI: lilac
render(W,H,'#D9CCFF','#B9A3FF',[('t',wave(150,520,1050,140,7,0),95,'#7A4DFF',0,0.08),('s',820,300,150,40,'#F3EEFF',0.9),('s',360,260,110,60,'#FF9CC8',0.7),('s',980,690,120,80,'#FFD84D',0.5),('s',560,700,80,120,'#FFFFFF',0.9)],1,None,O+'ai.jpg')
# Tasarım: pink
render(W,H,'#FFD3E6','#FFA9CF',[('t',[(200,200,0),(500,420,0),(300,640,0),(700,720,0),(1000,520,0)],80,'#FF5FA2',0,0.15),('s',860,260,170,40,'#FFF3F8',0.8),('s',420,300,95,80,'#7A4DFF',0.6),('s',1020,760,90,60,'#FF7A3D',0.5)],2,1,O+'tasarim.jpg')
# UX: yellow
render(W,H,'#FFE680','#FFC93D',[('s',600,450,260,0,'#FFF6CC',0.6),('t',[(140,780,0),(380,560,0),(620,780,0),(860,560,0),(1100,780,0)],60,'#0E0E0E',40,0.0),('s',300,250,90,60,'#FF7A3D',0.6),('s',960,240,70,80,'#C8B5FF',0.8)],3,None,O+'ux.jpg')
# Istanbul: lime
render(W,H,'#EAF89A','#C9E84A',[('s',380,560,230,0,'#FF7A3D',0.5),('s',760,420,180,30,'#FFFFFF',0.9),('t',wave(100,240,1100,80,6,0),55,'#2E7D5B',60,0.1),('s',1000,740,110,90,'#C8B5FF',0.7)],4,1,O+'istanbul.jpg')
# NBA: dark with orange ball
render(W,H,'#1A1A1A','#2E2E2E',[('s',620,470,300,0,'#FF6A2A',0.35),('t',[(320,250,0),(620,470,0),(920,700,0)],14,'#1A1A1A',300,0),('s',230,740,70,40,'#C8B5FF',0.6)],5,1,O+'nba.jpg')
# pills (wide)
render(900,360,'#CFE3FF','#9EC5FF',[('t',wave(60,190,840,70,6,0),70,'#FFD84D',0,0.12),('s',700,140,70,90,'#FF5FA2',0.7)],6,1,O+'pill1.jpg')
render(900,360,'#E4F46B','#C8E33D',[('s',300,200,120,0,'#7A4DFF',0.7),('s',520,170,90,20,'#FFFFFF',0.9),('s',690,220,110,10,'#FF7A3D',0.5)],7,None,O+'pill2.jpg')
# inspiration tiles
import random
pal=[('#FFC2DD','#FF9CC8','#7A4DFF'),('#C8B5FF','#A68BFF','#FFD84D'),('#FFE680','#FFC93D','#FF5FA2'),('#DDF26B','#B9DC3A','#7A4DFF'),('#CFE3FF','#9EC5FF','#FF7A3D'),('#FFD9C2','#FFB08A','#2E7D5B')]
for i,(a,b,c) in enumerate(pal):
    r=random.Random(i); objs=[('t',[(r.randint(80,300),r.randint(100,800),0),(r.randint(300,600),r.randint(100,800),0),(r.randint(500,800),r.randint(100,800),0)],r.randint(50,80),c,0,0.12)]
    for k in range(3): objs.append(('s',r.randint(150,750),r.randint(150,850),r.randint(60,150),r.randint(20,90),r.choice(['#FFFFFF','#0E0E0E','#FF7A3D','#FFD84D','#FF5FA2']),0.7))
    render(900,1000,a,b,objs,10+i,1 if i%2 else None,O+f'ins{i+1}.jpg')

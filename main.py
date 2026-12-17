#!/usr/bin/env python3
"""Deny Everything: cat on keyboard, paw planted, denying all.
Pure-stdlib 1024x1024 entry.png; bold flat shapes read at thumbnail."""
import os,struct,zlib
W=H=1024;buf=bytearray(W*H*3)
def B(x,y,c,a=1.0):
 if 0<=x<W and 0<=y<H:
  i=(y*W+x)*3
  for k in range(3):buf[i+k]=int(buf[i+k]*(1-a)+c[k]*a)
def R(x0,y0,x1,y1,c,a=1.0):
 for y in range(max(0,y0),min(H,y1)):
  for x in range(max(0,x0),min(W,x1)):B(x,y,c,a)
def E(cx,cy,rx,ry,c,a=1.0):
 for y in range(int(cy-ry),int(cy+ry)+1):
  for x in range(int(cx-rx),int(cx+rx)+1):
   d=((x-cx)/rx)**2+((y-cy)/ry)**2
   if d<=1:B(x,y,c,a if d<.97 else a*.6)
def C(cx,cy,r,c,a=1.0):E(cx,cy,r,r,c,a)
def P(pts,c,a=1.0):
 ys=[p[1] for p in pts]
 for y in range(max(0,min(ys)),min(H,max(ys)+1)):
  ns=[]
  for i in range(len(pts)):
   x1,y1=pts[i];x2,y2=pts[(i+1)%len(pts)]
   if (y1<=y<y2) or (y2<=y<y1):ns.append(x1+(y-y1)*(x2-x1)/(y2-y1))
  ns.sort()
  for i in range(0,len(ns)-1,2):R(int(ns[i]),y,int(ns[i+1])+1,y+1,c,a)
def L(x1,y1,x2,y2,w,c,a=1.0):
 r=w/2;dx,dy=x2-x1,y2-y1
 for y in range(int(min(y1,y2)-r),int(max(y1,y2)+r)+1):
  for x in range(int(min(x1,x2)-r),int(max(x1,x2)+r)+1):
   t=max(0.,min(1.,((x-x1)*dx+(y-y1)*dy)/(dx*dx+dy*dy)))
   if (x-x1-t*dx)**2+(y-y1-t*dy)**2<=r*r:B(x,y,c,a)
def RR(x0,y0,x1,y1,rad,c,a=1.0):
 R(x0+rad,y0,x1-rad,y1,c,a);R(x0,y0+rad,x1,y1-rad,c,a)
 for cx,cy in((x0+rad,y0+rad),(x1-rad,y0+rad),(x0+rad,y1-rad),(x1-rad,y1-rad)):C(cx,cy,rad,c,a)
SCR=(191,232,255);INK=(24,60,86);FR=(38,46,66)
ORG=(245,154,60);ORGD=(214,116,32);CRM=(255,240,214);PNK=(244,140,160)
DRK=(40,30,28);WHT=(255,255,255);RED=(232,76,76)
for y in range(H): # night gradient + glow
 t=y/H;R(0,y,W,y+1,tuple(int((22,35,61)[k]+(-10,-15,-23)[k]*t)for k in range(3)))
E(350,280,420,300,SCR,.16);E(350,280,300,210,SCR,.14)
RR(64,64,636,486,26,FR) # monitor
for y in range(92,458):
 t=(y-92)/366;R(92,y,608,y+1,tuple(int(SCR[k]+(-51,-27,-10)[k]*t)for k in range(3)))
R(300,486,400,540,FR);RR(230,532,470,562,12,FR)
for y,ws in[(130,[46,30,58,24,40]),(182,[30,62,26,48,34,22]),(234,[70,26,26,54,30]),
 (286,[24]*7),(338,[52,38,66,28,44])]: # gibberish rows
 x=128
 for w in ws:RR(x,y,x+w,y+22,9,INK,.85);x+=w+18
RR(128,392,150,430,4,RED);RR(168,398,330,420,9,INK,.85) # cursor
R(0,880,W,H,(52,42,58));E(512,985,520,90,(0,0,0),.25) # desk
P([(120,1024),(820,1024),(700,690),(250,690)],(208,214,226)) # keyboard
P([(120,1024),(820,1024),(800,972),(150,972)],(150,160,178))
for row in range(4):
 y0=716+row*66;kw=52+row*7
 for col in range(8):
  x0=268-row*26+col*(kw+12)
  if x0+kw>830-row*4:break
  RR(x0,y0,x0+kw,y0+46,9,RED if(row,col)in((2,3),(3,3))else(238,241,247))
RR(330,958,640,1002,10,(238,241,247)) # spacebar
for i in range(26): # striped tail
 t=i/25;C(int(520-330*t),int(982-96*t**1.6+20*t**3),34,ORGD if i%6 in(3,4)else ORG)
E(712,790,238,262,ORG);E(700,845,138,168,CRM) # body+belly
for dx in(-150,-70,90,165):L(712+dx,640+abs(dx)//3,712+dx*1.12,730+abs(dx)//3,17,ORGD,.75)
L(615,795,478,878,84,ORG);E(462,892,70,46,ORG) # planted paw on keys
for dx in(-36,0,36):L(462+dx,864,462+dx,896,7,ORGD)
L(855,770,905,640,80,ORG);E(912,600,62,74,ORG);E(912,622,30,34,PNK) # denying paw
for dx,dy in((-38,-34),(0,-48),(38,-34)):E(912+dx,600+dy,15,19,PNK)
P([(566,330),(596,168),(692,282)],ORG);P([(858,330),(828,168),(732,282)],ORG) # ears
P([(592,306),(610,216),(662,282)],PNK);P([(832,306),(814,216),(762,282)],PNK)
C(712,440,196,ORG)
for dx in(-64,0,64):L(712+dx,262,712+dx,322,16,ORGD,.8)
E(712,545,108,74,CRM);E(640,520,44,26,PNK,.45);E(784,520,44,26,PNK,.45)
for cx in(632,792): # innocent side-eye toward monitor
 E(cx,438,52,62,WHT);C(cx-26,446,21,DRK);C(cx-33,438,7,WHT)
 L(cx-46,352,cx+40,338,11,ORGD)
P([(690,516),(734,516),(712,540)],PNK)
L(712,540,712,556,6,DRK);L(712,556,688,570,6,DRK);L(712,556,736,570,6,DRK)
for dy,tilt in((-16,-26),(8,0),(32,28)):
 L(600,528+dy,452,528+dy+tilt,6,WHT,.85);L(824,528+dy,972,528+dy+tilt,6,WHT,.85)
P([(928,300),(902,362),(954,362)],SCR);C(928,364,27,SCR);C(918,356,8,WHT) # sweat
def main():
 out=os.environ.get("MAKEFUN_OUTPUT_DIR","/output");os.makedirs(out,exist_ok=True)
 raw=b"".join(b"\x00"+bytes(buf[y*W*3:(y+1)*W*3])for y in range(H))
 def chunk(t,d):
  c=struct.pack(">I",len(d))+t+d;return c+struct.pack(">I",zlib.crc32(t+d)&0xffffffff)
 png=(b"\x89PNG\r\n\x1a\n"+chunk(b"IHDR",struct.pack(">IIBBBBB",W,H,8,2,0,0,0))
  +chunk(b"IDAT",zlib.compress(raw,9))+chunk(b"IEND",b""))
 open(os.path.join(out,"entry.png"),"wb").write(png)
 print(f"entry.png {W}x{H} {len(png)} bytes")
if __name__=="__main__":main()

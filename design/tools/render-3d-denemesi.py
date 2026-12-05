import numpy as np, math, random, sys
from PIL import Image, ImageFilter
def hexc(h): h=h.lstrip('#'); return np.array([int(h[i:i+2],16)/255 for i in (0,2,4)])
L=np.array([-0.45,-0.6,0.66]); L/=np.linalg.norm(L); H=L+np.array([0,0,1.0]); H/=np.linalg.norm(H)
def render(W,Hh,bg,bg2,objs,seed=0,blur_dir=None,out=None):
    rng=np.random.default_rng(seed)
    yy,xx=np.mgrid[0:Hh,0:W].astype(np.float32)
    # background: soft vertical/radial gradient
    t=np.clip((xx/W*0.4+yy/Hh*0.6),0,1)[...,None]
    img=hexc(bg)*(1-t)+hexc(bg2)*t
    zbuf=np.full((Hh,W),-1e9,np.float32); col=img.copy(); mask=np.zeros((Hh,W),np.float32)
    spheres=[]
    for o in objs:
        if o[0]=='s': spheres.append(o[1:])
        elif o[0]=='t': # tube: points list, radius, color, z
            pts,r,c,z,rv=o[1:]
            P=np.array(pts,float); n=len(P)
            # catmull-rom-ish sampling
            samp=[]
            for i in range(n-1):
                p0=P[max(i-1,0)];p1=P[i];p2=P[i+1];p3=P[min(i+2,n-1)]
                for s in np.linspace(0,1,40,endpoint=False):
                    s2=s*s;s3=s2*s
                    samp.append(0.5*((2*p1)+(-p0+p2)*s+(2*p0-5*p1+4*p2-p3)*s2+(-p0+3*p1-3*p2+p3)*s3))
            for k,q in enumerate(samp):
                rr=r*(1+rv*math.sin(k/len(samp)*math.pi*2*3))
                spheres.append((q[0],q[1],rr,z+q[2] if len(q)>2 else z,c,0.25))
    # shadow pass
    sh=Image.new('L',(W,Hh),0); sharr=np.zeros((Hh,W),np.float32)
    for s in spheres:
        cx,cy,r=s[0],s[1],s[2]; sx,sy=cx+r*0.35,cy+r*0.55
        x0,x1=int(max(sx-r,0)),int(min(sx+r,W)); y0,y1=int(max(sy-r,0)),int(min(sy+r,Hh))
        if x0>=x1 or y0>=y1: continue
        dx=xx[y0:y1,x0:x1]-sx; dy=yy[y0:y1,x0:x1]-sy
        sharr[y0:y1,x0:x1]=np.maximum(sharr[y0:y1,x0:x1],(dx*dx+dy*dy<r*r)*1.0)
    sh=np.array(Image.fromarray((sharr*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(W/28)))/255.0
    col=col*(1-0.28*sh[...,None])
    for s in spheres:
        cx,cy,r,z,c=s[:5]; gloss=s[5] if len(s)>5 else 0.6
        x0,x1=int(max(cx-r,0)),int(min(cx+r+1,W)); y0,y1=int(max(cy-r,0)),int(min(cy+r+1,Hh))
        if x0>=x1 or y0>=y1: continue
        dx=(xx[y0:y1,x0:x1]-cx)/r; dy=(yy[y0:y1,x0:x1]-cy)/r
        d2=dx*dx+dy*dy; inside=d2<1
        nz=np.sqrt(np.clip(1-d2,0,1)); depth=z+nz*r
        upd=inside&(depth>zbuf[y0:y1,x0:x1])
        N=np.stack([dx,dy,nz],-1)
        diff=np.clip(N@L,0,1); spec=np.clip(N@H,0,1)**36; rim=(1-nz)**2.2
        base=hexc(c)
        sss=0.5+0.5*diff  # soft, clay-like
        shade=base*(0.42+0.68*sss)[...,None]+gloss*spec[...,None]*0.9+rim[...,None]*(base*0.35+0.12)
        # edge AA
        a=np.clip((1-np.sqrt(d2))*r/1.2,0,1)[...,None]
        region=col[y0:y1,x0:x1]
        region[upd]=(shade*a+region*(1-a))[upd]
        zbuf[y0:y1,x0:x1][upd]=depth[upd]; mask[y0:y1,x0:x1][upd]=1
    img=np.clip(col,0,1)
    im=Image.fromarray((img*255).astype(np.uint8))
    # hilal filtresi: motion blur band + grain + soft glow
    if blur_dir:
        arr=np.array(im).astype(np.float32); acc=np.zeros_like(arr); n=18
        for i in range(n): acc+=np.roll(arr,int(i*blur_dir*W/n/12),axis=1)
        acc/=n; m=np.clip((yy/Hh-0.15)*1.6,0,1)[...,None]*0.55
        im=Image.fromarray(np.clip(arr*(1-m)+acc*m,0,255).astype(np.uint8))
    glow=im.filter(ImageFilter.GaussianBlur(W/60))
    arr=np.array(im).astype(np.float32)*0.86+np.array(glow).astype(np.float32)*0.14
    # grade: lift saturation slightly
    g=arr.mean(-1,keepdims=True); arr=g+(arr-g)*1.12
    arr+=rng.normal(0,7,arr.shape[:2])[...,None]
    Image.fromarray(np.clip(arr,0,255).astype(np.uint8)).save(out,quality=84)

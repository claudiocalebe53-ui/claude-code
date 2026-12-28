import numpy as np
from PIL import Image, ImageFilter
rng=np.random.default_rng(4)
def fbm(h,w,base=4,o=6,sx=1):
    a=np.zeros((h,w));amp=1
    for i in range(o):
        f=base*2**i
        n=Image.fromarray(rng.random((f+1,max(2,int(f*sx)+1))).astype('f4')).resize((w,h),Image.BICUBIC)
        a+=amp*np.asarray(n);amp*=.5
    a-=a.min();return a/a.max()
def save(n,rgb,al):Image.fromarray((np.dstack([rgb,al]).clip(0,1)*255).astype('u1')).save(n)
# chama
H,W=768,512
y,x=np.mgrid[0:H,0:W];v=1-y/H;u=(x/W-.5)*2
for k in range(2):
    n=fbm(H,W,3,6,1.6);u2=u+(n-.5)*1.1*v
    d=np.abs(u2)/(.62*(1-v)**.75*np.minimum(1,(v+.12)*4)+1e-3)
    f=(1.15-d+(fbm(H,W,5,5,2)-.5)*1.3*(.3+v)).clip(0,1)*np.minimum(1,v*12)
    save(f'fire{k}.png',np.dstack([np.minimum(1,f*3+.4),(f**1.1)*.95+.06,(f**3)*.6]),np.minimum(1,f*2.4)*(1-v**3))
# fumaca
S=512;y,x=np.mgrid[0:S,0:S]/S*2-1
for k in range(3):
    n=fbm(S,S,4,6);r=np.hypot(x,y)
    a=((1-r)*1.7+(n-.5)*1.8).clip(0,1)*(1-r).clip(0,.25)*4
    s=.35+.65*(n*.7+.3*(-y*.5+.5));save(f'smoke{k}.png',np.dstack([s]*3),a**1.2)

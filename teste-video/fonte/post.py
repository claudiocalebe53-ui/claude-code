import sys,numpy as np
from PIL import Image,ImageFilter,ImageDraw,ImageFont
i,o=sys.argv[1:3];im=Image.open(i).convert('RGB');W,H=im.size;a=np.asarray(im).astype('f4')/255
def bl(x,r):return np.asarray(Image.fromarray((x.clip(0,1)*255).astype('u1')).filter(ImageFilter.GaussianBlur(r))).astype('f4')/255
L=a.max(2,keepdims=True);sat=L-a.min(2,keepdims=True)
b=a*((L-.68)/.3).clip(0,1)*(.25+sat*1.5).clip(0,1)
a=1-(1-a)*(1-.5*bl(b,W*.012))*(1-.5*bl(b,W*.045))
g=a@np.array([.3,.59,.11],'f4');g=g[...,None];a=g+(a-g)*1.28
a=a+(a-.5)*.10+.012
sh=(1-g)**2;a+=sh*np.array([-.012,.004,.02],'f4')
y,x=np.mgrid[0:H,0:W];v=((x/W-.5)**2*1.1+(y/H-.5)**2*.9);a*=(1-.55*v)[...,None]
a+=np.random.default_rng(1).normal(0,.008,(H,W,1))
im=Image.fromarray((a.clip(0,1)*255).astype('u1'))
import glob
f=[p for p in glob.glob('/usr/share/fonts/**/*.ttf',recursive=True)];pick=[p for k in('Black','ExtraBold','Bold') for p in f if k in p and 'Sans' in p and 'Obl' not in p and 'Ital' not in p and 'Mono' not in p][0];print(pick)
d=ImageDraw.Draw(im)
def t(s,cy,sz,c):
    F=ImageFont.truetype(pick,int(sz*W));k=int(sz*W*.13);d.text((W/2+k*.3,cy*H+k*.8),s,font=F,fill='#120c14',stroke_width=k,stroke_fill='#120c14',anchor='mm');d.text((W/2,cy*H),s,font=F,fill=c,stroke_width=k,stroke_fill='#120c14',anchor='mm')
t('60 SEGUNDOS',.085,.085,'#ffdc55');t('PRA SALVAR O ARRAIÁ',.128,.042,'#ffffff');t('CORRE!',.865,.052,'#ffdc55')
im.save(o)

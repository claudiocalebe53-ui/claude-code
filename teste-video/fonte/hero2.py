import numpy as np
from PIL import Image,ImageFilter
from scipy import ndimage as nd
im=Image.open('shrug_src.png');bg=np.array([215,214,216.]);S=5
big=im.resize((im.width*S,im.height*S),Image.BICUBIC).filter(ImageFilter.GaussianBlur(1.5)).filter(ImageFilter.UnsharpMask(4,70,0))
a=np.asarray(big).astype(float);near=np.abs(a-bg).max(2)<26
lab,n=nd.label(near);sz=np.bincount(lab.ravel());edge=set(np.unique(np.r_[lab[0],lab[-1],lab[:,0],lab[:,-1]]))-{0}
B=np.isin(lab,list(edge))
# vao entre as pernas (fundo fechado)
leg=np.zeros_like(B);leg[int(B.shape[0]*.70):int(B.shape[0]*.905),int(B.shape[1]*.44):int(B.shape[1]*.60)]=1
for l in np.unique(lab[leg&near]):
    if l and l not in edge:
        yy,xx=np.where(lab==l)
        if leg[yy,xx].mean()>.97:B|=lab==l
D=nd.distance_transform_edt(~B);band=(D<9)
al=np.ones(B.shape);lum=a.mean(2);al[band]=np.clip((205-lum[band])/150,0,1);al[B]=0
c=a.copy();c[band&(D<7)]=(24,17,15)
Image.fromarray(np.dstack([c,al*255]).clip(0,255).astype('u1')).save('hero2.png')

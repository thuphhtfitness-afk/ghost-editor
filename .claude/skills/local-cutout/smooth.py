import sys,numpy as np
from PIL import Image
from scipy import ndimage as ndi
src,dst=sys.argv[1:3]
im=np.array(Image.open(src).convert('RGBA')).astype(np.float32)
a=im[...,3]/255
# drop small specks / fill small holes
b=a>0.5
lab,n=ndi.label(b)
if n:
    sz=ndi.sum(b,lab,range(1,n+1)); keep=np.isin(lab,[i+1 for i,s in enumerate(sz) if s>=max(400,0.0004*b.size)])
else: keep=b
holes=ndi.binary_fill_holes(keep)&~keep
lab2,n2=ndi.label(holes)
if n2:
    hs=ndi.sum(holes,lab2,range(1,n2+1)); fill=np.isin(lab2,[i+1 for i,s in enumerate(hs) if s<300]); keep=keep|fill
a=a*keep+ (keep&(a<0.5))*1.0
# smooth contour: blur then steep sigmoid (removes jaggies / wobble)
s=ndi.gaussian_filter(a,2.2)
t=np.clip((s-0.5)/0.18+0.5,0,1); t=t*t*(3-2*t)
# colors: inward propagation so no halo
core=ndi.binary_erosion(t>0.98,iterations=3)
idx=ndi.distance_transform_edt(~core,return_distances=False,return_indices=True)
rgb=im[...,:3][idx[0],idx[1]]
rgb=np.where((t>0.98)[...,None],im[...,:3],rgb)
Image.fromarray(np.dstack([rgb,t*255]).astype(np.uint8)).save(dst)

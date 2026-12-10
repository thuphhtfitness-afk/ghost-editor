import sys,numpy as np
from PIL import Image
from scipy import ndimage as ndi
src,dst=sys.argv[1:3]
im=np.array(Image.open(src).convert('RGBA')).astype(np.float32)
a=im[...,3]/255
core=ndi.binary_erosion(a>0.97,iterations=4)
idx=ndi.distance_transform_edt(~core,return_distances=False,return_indices=True)
rgb=im[...,:3][idx[0],idx[1]]
# alpha: slight 1px tighten, keep soft edge
a2=ndi.grey_erosion(a,size=(3,3)); a2=ndi.gaussian_filter(a2,0.7)
a2=np.clip((a2-0.1)/0.8,0,1)
out=np.dstack([rgb,a2*255]).astype(np.uint8)
Image.fromarray(out).save(dst)

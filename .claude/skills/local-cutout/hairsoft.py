"""Restore soft flyaway hair. usage: hairsoft.py raw.png smoothed.png out.png [head_frac=0.3]
Inside the head zone (top head_frac of the subject, soft-feathered) alpha = max(smoothed, raw)
and wisp colours come from the nearest opaque hair pixel, so strands stay soft, not stiff."""
import sys,numpy as np
from PIL import Image
from scipy import ndimage as ndi
raw=np.array(Image.open(sys.argv[1]).convert('RGBA')).astype(np.float32)
fin=np.array(Image.open(sys.argv[2]).convert('RGBA')).astype(np.float32)
frac=float(sys.argv[4]) if len(sys.argv)>4 else 0.3
H,W=raw.shape[:2];ar=raw[...,3]/255;af=fin[...,3]/255
ys=np.nonzero((ar>0.5).any(1))[0];y0,y1=ys[0],ys[-1]
hz=np.zeros((H,W),np.float32);hz[max(0,y0-20):int(y0+(y1-y0)*frac)]=1
hz=ndi.gaussian_filter(hz,10)
core=ndi.binary_erosion(ar>0.9,iterations=2)
idx=ndi.distance_transform_edt(~core,return_distances=False,return_indices=True)
rgbp=raw[...,:3][idx[0],idx[1]]
a=af*(1-hz)+np.maximum(af,ar)*hz
use=np.clip(a-af,0,1)[...,None]>0.02
rgb=np.where(use,rgbp,fin[...,:3])
Image.fromarray(np.dstack([rgb,a*255]).clip(0,255).astype(np.uint8)).save(sys.argv[3])

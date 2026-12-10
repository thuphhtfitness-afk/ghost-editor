import sys
from rembg import remove, new_session
from PIL import Image
s=new_session('birefnet-portrait')
for src,dst in zip(sys.argv[1::2],sys.argv[2::2]):
    out=remove(Image.open(src).convert('RGB'),session=s);out.save(dst);print(dst,out.size)

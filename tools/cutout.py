# Cut each car out of its photo (transparent background) into img/cut/NNN.webp.
# Needs: pip install "rembg[cpu]" pillow. Model: isnet-general-use (downloaded on first run).
import sys,os
from rembg import remove,new_session
from PIL import Image
src=sys.argv[1] if len(sys.argv)>1 else "img"; out=os.path.join(src,"cut"); os.makedirs(out,exist_ok=True)
s=new_session("isnet-general-use")
for f in sorted(os.listdir(src)):
    if not f.endswith(".webp"): continue
    o=os.path.join(out,f)
    if os.path.exists(o): continue
    im=Image.open(os.path.join(src,f)).convert("RGB")
    r=remove(im,session=s,post_process_mask=True)
    bb=r.getchannel("A").point(lambda v:255 if v>8 else 0).getbbox()
    if bb:
        p=int(max(r.size)*0.03);bb=(max(0,bb[0]-p),max(0,bb[1]-p),min(r.width,bb[2]+p),min(r.height,bb[3]+p));r=r.crop(bb)
    r.save(o,"WEBP",quality=86,method=6)
    print(f,flush=True)

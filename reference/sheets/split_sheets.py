# Splits a 4x2 pose sheet (transparent background) into walk/jump/duck/punch/kick/hit/ko/win PNGs.
# Run from the repo root: python3 reference/sheets/split_sheets.py   (needs: pip install pillow numpy opencv-python)
import numpy as np, cv2, sys
from PIL import Image
U='reference/sheets/'
files={n:n+'-sheet.png' for n in ['itishree','aayush','soumya','areeb','shantanu','milind','raval','prashant']}
POSES=['walk','jump','duck','punch','kick','hit','ko','win']
R='assets/fighters/'
report={}
for fid,fn in files.items():
    src=np.array(Image.open(U+fn).convert('RGBA')); H,W,_=src.shape
    im=src[:,:,:3].astype(np.int32)
    alpha=np.where(src[:,:,3]>110,src[:,:,3],0).astype(np.uint8)
    # drop faint smudges: keep only solid sprite pixels groups
    fg=(alpha>0).astype(np.uint8)
    grow=cv2.dilate(fg,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15)))
    n2,lab2,st2,cen2=cv2.connectedComponentsWithStats(grow)
    big=[k for k in range(1,n2) if st2[k,4]>4000]
    if len(big)!=8: print(fid,'components',len(big),[st2[k,4] for k in big]); 
    big.sort(key=lambda k:(0 if cen2[k][1]<H/2 else 1, cen2[k][0]))
    rgba=np.dstack([im.astype(np.uint8),alpha])
    frames={}
    for pose,k in zip(POSES,big):
        x,y,w,h=st2[k,0],st2[k,1],st2[k,2],st2[k,3]
        sub=rgba[y:y+h,x:x+w].copy(); sub[:,:,3]=np.where(lab2[y:y+h,x:x+w]==k,sub[:,:,3],0)
        frames[pose]=Image.fromarray(sub).crop(Image.fromarray(sub).getbbox())
    idle=Image.open(R+fid+'/roster-idle.png'); ih=idle.height
    ref=(frames['walk'].height+frames['punch'].height)/2
    k=ih/ref
    for pose,fr in frames.items():
        out=fr.resize((max(1,round(fr.width*k)),max(1,round(fr.height*k))),Image.LANCZOS)
        out.save(R+fid+'/'+pose+'.png',optimize=True)
    report[fid]=(round(k,3),{p:frames[p].size for p in POSES})
for k,v in report.items(): print(k,v[0])

import numpy as np, cv2
from PIL import Image
im=cv2.imread('/home/claude/maigo-pet/cat_icon.jpg'); h,w=im.shape[:2]
white=(im.min(axis=2)>200).astype(np.uint8)
n,lab,st,cen=cv2.connectedComponentsWithStats(white)
keep=np.zeros_like(white,bool)
for i in range(1,n):
    x0,y0,ww,hh,a=st[i]; cx,cy=cen[i]
    if x0>0 and y0>0 and x0+ww<w and y0+hh<h and cy<300: keep|=lab==i
bgm=(white>0)&~keep
alpha=np.where(bgm,0,255).astype(np.uint8)
light=im.min(axis=2).astype(float)
edge=(cv2.dilate(bgm.astype(np.uint8),np.ones((3,3)))>0)&~bgm&~keep
alpha=np.where(edge, np.clip((255-light)/(255-140)*255,0,255),alpha).astype(np.uint8)
def save(img,name):
    out=cv2.cvtColor(img,cv2.COLOR_BGR2BGRA); out[:,:,3]=alpha; cv2.imwrite(name,out)
save(im,'cat_orig.png')
hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV)
orange=((hsv[:,:,0]>5)&(hsv[:,:,0]<32)&(hsv[:,:,1]>90)&(hsv[:,:,2]>120))
hat=np.zeros_like(orange)
for x in range(w):
    ys=np.where(orange[:,x])[0]
    if len(ys): hat[ys.min():ys.max()+1,x]=True
hat=(cv2.morphologyEx(hat.astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3)))>0)&~bgm
im2=im.copy()
v=hsv[:,:,2].astype(float)/255; s=hsv[:,:,1].astype(float)/255
t=np.clip((v*s-0.15)/0.45,0,1)
red=np.array([45,40,210.]); wh=np.array([250,250,250.])
col=t[...,None]*red+(1-t[...,None])*wh
im2[hat]=col[hat].astype(np.uint8)
save(im2,'cat_xmas.png')
a=Image.open('cat_xmas.png');bg=Image.new('RGBA',a.size,(30,40,90,255));bg.alpha_composite(a);bg.convert('RGB').save('chk.png')

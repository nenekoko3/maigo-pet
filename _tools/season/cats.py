import numpy as np, cv2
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
hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV)
orange=((hsv[:,:,0]>5)&(hsv[:,:,0]<32)&(hsv[:,:,1]>90)&(hsv[:,:,2]>120))
hat=np.zeros_like(orange)
for x in range(w):
    ys=np.where(orange[:,x])[0]
    if len(ys): hat[ys.min():ys.max()+1,x]=True
hat=(cv2.morphologyEx(hat.astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3)))>0)&~bgm
v=hsv[:,:,2].astype(float)/255; s=hsv[:,:,1].astype(float)/255
t=np.clip((v*s-0.15)/0.45,0,1)
def make(A,B,name):
    im2=im.copy(); col=t[...,None]*np.array(A,float)+(1-t[...,None])*np.array(B,float)
    im2[hat]=col[hat].astype(np.uint8)
    out=cv2.cvtColor(im2,cv2.COLOR_BGR2BGRA); out[:,:,3]=alpha; cv2.imwrite(name,out)
make([120,60,30],[245,245,245],'cat_nenmatsu.png')   # 紺×白
make([45,40,205],[70,190,240],'cat_shogatsu.png')    # 赤×金

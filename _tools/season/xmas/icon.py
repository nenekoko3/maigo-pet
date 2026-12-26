from PIL import Image, ImageDraw, ImageFilter
import random, math
cat=Image.open('cat_xmas.png').crop((40,0,472,512))
S=800
def base(top,bot):
    im=Image.new('RGB',(S,S));d=ImageDraw.Draw(im)
    for y in range(S):
        t=y/S;c=tuple(int(top[i]*(1-t)+bot[i]*t) for i in range(3));d.line([(0,y),(S,y)],fill=c)
    return im
def dots(im,col,n,rmax,seed,alpha=255):
    lay=Image.new('RGBA',(S,S));d=ImageDraw.Draw(lay);r=random.Random(seed)
    for _ in range(n):
        x,y=r.randint(0,S),r.randint(0,S);rr=r.uniform(2,rmax)
        d.ellipse([x-rr,y-rr,x+rr,y+rr],fill=col+(int(alpha*r.uniform(.5,1)),))
    im.paste(lay,(0,0),lay)
def star(d,cx,cy,R,col):
    pts=[];
    for i in range(10):
        a=-math.pi/2+i*math.pi/5;rr=R if i%2==0 else R*.42
        pts.append((cx+rr*math.cos(a),cy+rr*math.sin(a)))
    d.polygon(pts,fill=col)
def flake(d,cx,cy,R,col,w=5):
    for k in range(3):
        a=k*math.pi/3
        d.line([(cx-R*math.cos(a),cy-R*math.sin(a)),(cx+R*math.cos(a),cy+R*math.sin(a))],fill=col,width=w)
def halo(im,col,cx,cy,R):
    lay=Image.new('RGBA',(S,S));d=ImageDraw.Draw(lay)
    d.ellipse([cx-R,cy-R,cx+R,cy+R],fill=col);lay=lay.filter(ImageFilter.GaussianBlur(40));im.paste(lay,(0,0),lay)
def putcat(im,scale=.86,dy=40):
    h=int(S*scale);w=int(cat.width*h/cat.height);c=cat.resize((w,h),Image.LANCZOS)
    im.paste(c,((S-w)//2,S-h+dy),c)
out=[]
# 1 夜空
im=base((14,22,60),(40,52,110));dots(im,(255,255,255),90,4,1);halo(im,(255,250,220,140),400,420,260)
d=ImageDraw.Draw(im);d.ellipse([-100,690,900,1000],fill=(230,238,252));putcat(im);im.save('icon_1_yozora.png');out.append(im)
# 2 赤
im=base((200,40,50),(150,20,35));dots(im,(255,255,255),70,6,2,230)
d=ImageDraw.Draw(im);[flake(d,x,y,r,(255,255,255,),4) for x,y,r in [(110,130,40),(690,170,34),(640,560,26),(120,520,30)]]
halo(im,(255,235,235,170),400,420,250);putcat(im);im.save('icon_2_aka.png');out.append(im)
# 3 緑＋金の星
im=base((30,105,70),(15,70,45));dots(im,(255,225,140),60,3,3)
d=ImageDraw.Draw(im);[star(d,x,y,r,(245,200,80)) for x,y,r in [(130,140,46),(680,120,34),(700,470,26),(100,470,30),(400,70,22)]]
putcat(im);im.save('icon_3_midori.png');out.append(im)
# 4 白雪
im=base((236,244,255),(205,222,245));dots(im,(170,195,230),50,5,4,200)
d=ImageDraw.Draw(im);[flake(d,x,y,r,(140,175,225),5) for x,y,r in [(120,140,46),(690,150,40),(680,500,30),(110,500,34)]]
putcat(im);im.save('icon_4_shiroyuki.png');out.append(im)
# preview: circles
P=Image.new('RGB',(4*320+50,370),(255,255,255))
m=Image.new('L',(300,300));ImageDraw.Draw(m).ellipse([0,0,299,299],fill=255)
for i,o in enumerate(out):
    P.paste(o.resize((300,300),Image.LANCZOS),(10+i*320,35),m)
P.save('icon_preview.png')

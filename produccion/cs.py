import sys,glob
from PIL import Image,ImageDraw
d,o,c,w=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); a,b=(int(sys.argv[5]),int(sys.argv[6])) if len(sys.argv)>5 else (0,999); F=sorted(glob.glob(d+'/*.jpg'))[a:b]; h=round(w*16/9); S=Image.new('RGB',(c*w,-(-len(F)//c)*h))
for i,f in enumerate(F): m=Image.open(f).resize((w,h),Image.LANCZOS); ImageDraw.Draw(m).text((6,4),f.split('/')[-1][:-4],fill=(255,255,0),stroke_width=2,stroke_fill=(0,0,0)); S.paste(m,(i%c*w,i//c*h))
S.save(o,quality=88)

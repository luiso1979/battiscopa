import sys; from PIL import Image
o,c=sys.argv[1],int(sys.argv[2]); ims=[Image.open(p).convert('RGB') for p in sys.argv[3:]]; w,h=ims[0].size; r=(len(ims)+c-1)//c; k=min(1,1900/(w*c)); w2,h2=int(w*k),int(h*k)
W=Image.new('RGB',(w2*c,h2*r)); [W.paste(im.resize((w2,h2),Image.LANCZOS),((i%c)*w2,(i//c)*h2)) for i,im in enumerate(ims)]; W.save(o,quality=90)

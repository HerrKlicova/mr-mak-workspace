from PIL import Image,ImageDraw,ImageFont
import numpy as np
for k in ['front','detail','close','rear','macro','battle']:
 group=[Image.open(k+str(j)+'.png').convert('RGB') for j in range(4)]
 w=128 if k=='battle' else 410
 h=round(w*group[0].height/group[0].width)
 out=Image.new('RGB',(3*w,h+42),'#18212a')
 for j in range(3):
  out.paste(group[j].resize((w,h),Image.Resampling.LANCZOS),(j*w,42))
  ImageDraw.Draw(out).text((j*w+12,9),['Original    /    2K','Marso    /    Color 4K','Marso    /    PBR 4K'][j],fill='white',font=ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf',12 if w==128 else 18))
 out.save(k+'-sheet.jpg',quality=96,subsampling=0)
 pix=[np.array(im,dtype='f') for im in group]
 mask=np.max(abs(pix[0]-pix[0][0,0]),axis=-1)>4
 print(k,mask.sum(),[round(float(np.abs(pix[a]-pix[b])[mask].mean()),5) for a,b in [(0,1),(1,2),(2,3)]])

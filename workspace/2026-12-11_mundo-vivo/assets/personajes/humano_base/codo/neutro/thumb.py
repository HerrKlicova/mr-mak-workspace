from PIL import Image
out=Image.new("RGB",(900,500))
for i,(v,f) in enumerate([(1,0),(1,5),(5,5)]):
 for k,path in enumerate(["prior2/","frames/"]):
  if i==2 and k==0:img=Image.open("prior2/full0_016.png").crop((380,480,740,780))
  else:
   img=Image.open(f"{path}full{v}_{f:03d}.png")
   img=img.crop((140,350,740,850) if i<2 else (170,200,890,800))
  out.paste(img.resize((300,250)),(300*i,250*k))
out.save('inspect.png')

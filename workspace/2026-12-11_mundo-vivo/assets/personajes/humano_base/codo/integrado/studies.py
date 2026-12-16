from video import writer,draw,close
for mode,name,n,loops in [(0,'Neck',160,1),(1,'Stride',100,1)]:
 proc=writer(name)
 if not mode:
  for f in range(n):
   draw(proc,f'anat00_{f:03d}',f'anat01_{f:03d}','Neck and head   /   Front','Profile    ·    Unity study',2,'Neck' if f==24 else None)
 else:
  for j in range(5):
   for k in range(36 if j<3 else 72):
    f=round(k*100/(36 if j<3 else 72))%100
    draw(proc,f'anat10_{f:03d}',f'anat11_{f:03d}','Walking    /    Front','Hip, knee and foot    ·    '+('Half speed' if j>=3 else 'Side'),1,'Stride' if j==0 and k==9 else None)
 close(proc)

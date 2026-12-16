import bpy as b, os, sys, numpy as np
# Work in perceptual RGB on the packed sRGB albedo, never on a data map.
def paint(i):
 b.ops.wm.read_factory_settings(use_empty=True)
 b.ops.import_scene.gltf(filepath=os.path.abspath('D%d.glb'%i))
 im=next(x for x in b.data.images if x.size[0]>0)
 w,h=im.size
 print('SOURCE',i,w,h,im.colorspace_settings.name)
 pixels=np.empty((h,w,4),np.float32);im.pixels.foreach_get(pixels.ravel())
 rgb=pixels[:,:,:3]
 rgb[:]=np.maximum(rgb,0)**(1/2.2)
 lum=rgb@np.array([.25,.62,.13],np.float32)
 def clip(x):return np.clip(x,0,1)
 def ramp(x,a,c):return clip((x-a)/(c-a))
 def avg(x,d):return sum(np.roll(x,v,axis=k) for k in (0,1) for v in (d,-d))*.25
 broad=avg(avg(avg(lum,3),7),15)
 fine=lum-avg(avg(lum,1),2)
 grain=np.random.default_rng(128+i).standard_normal(lum.shape,dtype=np.float32)
 brush=(avg(grain,2)+np.roll(grain,1,1)+np.roll(grain,-1,1))*.005
 def tint(x,col):rgb[:]+=x[:,:,None]*np.array(col,np.float32)
 r,g,bl=rgb.transpose(2,0,1)
 dark=clip(1-lum*2.35)
 mid=4*lum*(1-lum)
 # Broken dark contour and dry highlights taper at black and paper white.
 edge=np.clip(lum-broad,-.14,.14)
 detail=(.39*edge+.36*fine+brush)*(.2+.8*mid)
 if i==1:
  tint(mid,(.03,-.007,.014));tint(dark,(.025,.016,.028))
  tint(detail,(.8,.74,.7))
 elif i in [2,4,5]:
  linen=ramp(bl,.28,.56)*ramp(lum,.46,.74) if i==2 else np.zeros_like(lum)
  bronze=(1-linen)*ramp(lum,.15,.4)
  patina=bronze*ramp(bl-g,-.24,-.09)*ramp(.68-lum,0,.25)
  tint(bronze*mid,(-.072,-.089,-.012))
  tint(patina,(-.16,.045,.045))
  tint(linen,(.006,.042,.093))
  tint(dark,(.025,.01,.025))
  tint(detail*(1.55-.65*linen), (1,.94,.76))
  tint(bronze*ramp(edge,.04,.14),(.115,.087,.038))
 elif i in (6,7):
  dye=ramp(bl-r,-.01,.066)
  tint(dye*mid,(-.033,.014,.053))
  tint((1-dye)*mid,(.063,.041,.018))
  tint(detail,(1,1,.92))
 elif i in (3,8):
  tint(mid,(-.018,.017,.065 if i==3 else .033))
  tint(detail,(.88,.8,.69))
 else:
  tint(dark,(.022,.009,.023))
  tint(mid,(.025,-.008,-.006))
  tint(detail,(1.24,1.08,.88))
  tint(ramp(edge,.055,.14)*mid,(.052,.032,.011))
 rgb[:]=clip(rgb)**2.2
 im.pixels.foreach_set(pixels.ravel());im.update()
 im.filepath_raw=os.path.abspath('Finish%d.png'%i);im.file_format='PNG';im.save()
for arg in sys.argv[sys.argv.index('--')+1:]:paint(int(arg))


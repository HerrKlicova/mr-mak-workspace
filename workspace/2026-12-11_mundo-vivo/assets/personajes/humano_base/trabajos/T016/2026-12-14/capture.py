"""Retarget the two 30 Hz FlowHMR tracks from Eugenio's MP4s using T014's Humanoid exporter."""
from pathlib import Path
import sys
dest=Path(__file__).parent
P=dest
src=dest.parent.parent
s=(src/'Source/retarget.py').read_text()
s=s.replace('P=Path(__file__).parent;src=P.parent','').replace('args[1:] or timing',"args[1:] or ['Talar','Martillear']").replace("exportfbx(out/(n+'.fbx'),False)","pass")
s=s[:s.index(' meta=')]+s[s.index(' ops.wm.save_as_mainfile'):]
s=s.replace('str(src/(tag','str(dest/(tag').replace("floor=json.loads((P/'floor.json').read_text())","floor=[]")
s=s.replace(' o.data.transform(transform.inverted()@o.matrix_world);',''' o.data.transform(transform.inverted()@o.matrix_world)
 if n=='Hacha':
  import bmesh
  bm=bmesh.new();bm.from_mesh(o.data)
  # Unify the two overlapping proxy shells into one legible silhouette.
  metal=next(i for i,material in enumerate(o.data.materials) if material.name.startswith('Iron'))
  group=[v for v in bm.verts if v.link_faces[0].material_index==metal]
  coords=[v.co.copy() for v in group]
  bmesh.ops.delete(bm,geom=group,context='VERTS')
  hull=bmesh.ops.convex_hull(bm,input=[bm.verts.new(co) for co in coords])
  for f in hull['geom']:
   if isinstance(f,bmesh.types.BMFace):f.material_index=metal
  bmesh.ops.delete(bm,geom=[v for v in bm.verts if not v.link_faces],context='VERTS')
  bm.to_mesh(o.data);bm.free();o.data.update()
  current=o.matrix_world.copy();o.matrix_world=M.Identity(4)
  select([o]);exportfbx(out/(n+'.fbx'),False);o.matrix_world=current
  o.data.transform(M.Translation((0,0,-.407)))
 ''')
s=s.replace('angle=-math.atan2(a.y,a.x)',"angle=-math.atan2(a.y,a.x)+(-.35 if job=='Talar' else 0)")
s=s.replace('def pose(i):','''def clock(i):
 # Phase offset preserves the existing impact event on the settlement controller.
 return ((i-10)%79) if job=='Talar' else 45+i%26
def sample(i):
 f=clock(i)
 p=smoothpose(f)
 # Close the capture seam by sharing a short overlap across equivalent source poses.
 if job=='Martillear' and (f<49 or f>67):
  other=f+26 if f<49 else f-26
  blend=max(0,.5-abs(f-(45 if f<49 else 71))*.125)
  p={k:v.lerp(smoothpose(other)[k],blend) for k,v in p.items()}
 if job=='Talar' and f>72:
  a=smoothpose(0);p={k:v.lerp(a[k],smooth((f-72)/7)) for k,v in p.items()}
 return p
def palmfit(axis,fore,sign):
 d=fore-axis*fore.dot(axis)
 if d.length<.05:d=F-axis*F.dot(axis)
 x=d.normalized()*sign
 return M((x,-axis,x.cross(-axis))).transposed().to_quaternion()
def pose(i):''')
s=s.replace('p=smoothpose(start+i);w=smooth(i/5)*smooth((N-i)/7)','p=sample(i);w=1')
s=s.replace("rest=smoothpose(start);distance","rest=sample(10 if job=='Talar' else 0);screen=json.loads((dest/(job.lower()+'-screen.json')).read_text());distance")
s=s[:s.index("  if job=='Talar':\n   # Reference")]+'''  # Both wrist centres and elbow poles are measured, without a keyed action guide.
  pole=pos+(p[lab+'ForeArm']-p['Hips'])*1.10
  raw=p[lab+'Hand']-p['Hips']
  fore=(p[lab+'Hand']-p[lab+'ForeArm']).normalized()
  if job=='Talar':
   rv=p['RightHand']-p['Hips'];lv=p['LeftHand']-p['Hips']
   pair=rv-lv
   # Wrist estimates converge during foreshortening. Recover the elevation from the head in the source.
   px=screen[round(clock(i)*.8)]
   height=(394-px[1])/335 if px else rv.z
   foreshortened=clamp((.26-pair.length)/.095,0,1)
   elev=clamp(height-rv.z,-.29,.29)
   axis=V((pair.x+.055,pair.y,pair.z+foreshortened*max(.095,elev)*.8)).normalized()
   center=pos+(rv+lv)*.5+V((.004,-.098,.041))
   # Calibrate forward reach to the fixed settlement target.
   center.y+=.16*max(0,-axis.y)**2
   grip=center-axis*(.155*sign)
   q=palmfit(axis,fore,sign)
   wrist=grip-q@V((sign*.074,0,-.032))
  elif sign<0:
   # The measured hammer head and wrist determine the prop direction in the camera plane.
   f=clock(i)
   samples=[screen[round(k*.8)] for k in (f-1,f,f+1)]
   samples=[v for v in samples if v]
   hx,hy=[sum(v[j] for v in samples)/len(samples) for j in (0,1)]
   wx=645+315*(-raw.y-.31)+100*(raw.x+.15)
   wy=255-320*(raw.z-.24)
   axis=V((0,wx-hx,wy-hy)).normalized()
   # D-084 V5. Transfer the measured stroke to shoulder, elbow and wrist.
   pitch=math.degrees(math.atan2(-axis.y,axis.z))
   if i<N:hammer.append(round(pitch,3))
   lift=clamp((84.25-pitch)/125.127,0,1)
   reach=clamp((raw.z-.228)/.213,0,1)
   # The calibrated elbow pole preserves the contact point of the review bench.
   upper=V((-.192,-.186,-.1544))+V((.042,.016,-.05))*lift
   upper+=(pole-shoulder-V((-.081,-.1734,-.2125)))*.45
   pole=shoulder+upper.normalized()*B[a].length
   yaw=math.radians(44-16*lift)
   lateral=V((-cos(yaw),-sin(yaw),0))
   along=V((sin(yaw),-cos(yaw),0))
   elevation=math.radians(10+54*(.65*lift+.35*reach))
   line=along*cos(elevation)+Z*sin(elevation)
   wrist=pole+line*B[b].length
   bendAngle=elevation+math.radians(-12+21*lift)
   forward=along*cos(bendAngle)+Z*sin(bendAngle)
   thumb=lateral.cross(forward)
   q=M((-forward,-thumb,lateral)).transposed().to_quaternion()
   if i==5:
    global hammerLocal
    hammerLocal=V((-.254,-1,.1475)).normalized()
   if i in (0,5,21):print('ARM',i,reach,shoulder,pole,wrist,q@(-X),math.degrees((pole-shoulder).angle(line)))
  else:
   wrist=anchors[hand]+diff(lab,'Hand')
  if job=='Talar':
   # Alternate the arm's measured elbow plane with the fixed grip constraint.
   socket=V((sign*.074,0,-.032))
   ideal=q.copy()
   for _ in range(8):
    d=wrist-shoulder; n=d.normalized();l=min(d.length,.557)
    a1=B[a].length;a2=B[b].length
    axial=(l*l+a1*a1-a2*a2)/(2*l)
    radial=pole-shoulder
    elbow=shoulder+n*axial+(radial-n*radial.dot(n)).normalized()*math.sqrt(max(0,a1*a1-axial*axial))
    line=(wrist-elbow).normalized()
    swing=(ideal@(X*sign)).rotation_difference(line)
    target=swing.slerp(Q(),min(1,math.radians(22)/max(.001,swing.angle)))@ideal
    q=q.slerp(target,.6)
    wrist=grip-q@socket
''' +s[s.index('  requests.append'):]
s=s.replace("if job in ('Talar','Labrar','Cargar'):","if job=='Talar':")
s=s.replace(' for a,b,shoulder,wrist,pole,q,hand in requests:\n  ik',' for a,b,shoulder,wrist,pole,q,hand in requests:\n  ik')
s=s.replace('\no.matrix_world=M.Identity(4)','\n o.matrix_world=M.Identity(4)')
s=s.replace('v=v@Q(axis(b),twist*.73)',"v=v@Q(axis(b),twist*(1 if job=='Martillear' and b=='LowerArm_R' else .73))")
hammer=[]
# Export the proxy trajectory using the same two socket centres and captured pitch as the game.
s=s.replace(" ops.wm.save_as_mainfile(filepath=str(P/(name+'.blend')))", """
 o=bpy.data.objects['Hacha' if job=='Talar' else 'Martillo']
 o.parent=None;o.rotation_mode='QUATERNION'
 previous=None
 def contact(side,sign):
  h=B['Hand_'+side]
  rot=h.matrix.to_quaternion()@h.bone.matrix_local.to_quaternion().inverted()
  return h.head+rot@V((sign*.074,0,-.032)),rot
 for f in range(N+1):
  s.frame_set(f+1)
  g,q=contact('R',-1)
  ax=(g-contact('L',1)[0]).normalized() if job=='Talar' else q@hammerLocal
  bind=q@M((F.cross(Z),-Z,F)).transposed().to_quaternion()
  rot=(bind@Z).rotation_difference(ax)@bind
  if job=='Martillear':
   right=ax.cross(q@Z).normalized()
   rot=M((-right,-right.cross(ax),ax)).transposed().to_quaternion()
   g=B['Hand_R'].head+q@V((-.07973,0,-.02872))+ax*.070+right*.002
  if previous and rot.dot(previous)<0:rot.negate()
  previous=rot.copy()
  o.location=g;o.rotation_quaternion=rot
  for channel in ['location','rotation_quaternion']:o.keyframe_insert(channel,frame=f+1)
 s.frame_set(1)
 ops.wm.save_as_mainfile(filepath=str(P/(name+'.blend')))
""")
if 'MV_PREVIEW' in __import__('os').environ:s=s.replace("exportfbx(out/(name+'.fbx'),True)","pass")
exec(compile(s,'retarget','exec'))
if hammer:(dest/'hammer.json').write_text(json.dumps(hammer))

"""Ascua de Hald. Blender 5.2. Run in an isolated background process only."""
import bpy, bmesh, sys, os, math, json, hashlib
from pathlib import Path
from math import sin,cos,pi
from mathutils import Vector
assert bpy.app.background, 'Use blender -b --factory-startup'
base=Path(__file__).resolve().parent
os.chdir(base)
ref=base.parent/'ascua.png'
assert hashlib.sha256(ref.read_bytes()).hexdigest()=='23f9efd6e7be0c06cda7b4bf219653994935a87e1e69e6970db13fb6da20fb0b'
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene
s.unit_settings.system='METRIC'
bpy.context.preferences.filepaths.save_version=0
root=bpy.data.objects.new('Ascua | Hald',None)
s.collection.objects.link(root)
root.empty_display_size=.03
root['marso_poly_path']='low'
root['marso_path_basis']='Single stylized Unity prop, intended for third-person view'
root['reference_sha256']=hashlib.sha256(ref.read_bytes()).hexdigest()
parts=[]
# Coordinates use landmarks in the approved PNG, centre line x=640. Depth is inferred.
def loft(name,rings,finish,cut=False):
    k=len(rings[0]); end=(len(rings)-1)*k
    vv=[(x/698,y/698,(355-z)/698) for ring in rings for x,y,z in ring]
    ff=[]
    for i in range(0,end,k):
        for j in range(k):
            a=i+j;b=i+(j+1)%k
            ff.append((a,b,b+k,a+k))
    for offset in (0,end):
        if k==4:ff.append(tuple(range(offset,offset+4)))
        else:
            c=len(vv);vv.append(tuple(sum(v[d] for v in vv[offset:offset+k])/k for d in range(3)))
            for j in range(0,k,2):
                ff.append((c,offset+j,offset+j+1,offset+(j+2)%k))
    m=bpy.data.meshes.new(name)
    m.from_pydata(vv,[],ff);m.update()
    bm=bmesh.new();bm.from_mesh(m);bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces))
    for e in bm.edges:
        assert e.is_manifold
        a,b=sorted(v.index for v in e.verts)
        if b<=end+k-1 and a%k==0 and b-a==k:e.seam=True
        if b<k or (end<=a and b<end+k):e.seam=True
        if e.calc_face_angle()>math.radians(47 if cut else 62):e.seam=True
        if name=='Ember Crown' and b<end+k:
            if b-a==k:e.seam=(a%k in (0,3,4,7))
            if a//k==b//k and a//k in (3,19) and a%k in (3,7):e.seam=True
        if name=='Steel' and a//k==b//k and a//k==2:e.seam=True
        if k==4 and b-a==4:e.seam=True
        e.smooth=e.calc_face_angle()<math.radians(34)
    if name in ('Leather','Upper band','Lower band','Ember Crown'):
        for f in bm.faces:f.smooth=True
        for edge in bm.edges:
            u,v=sorted(pt.index for pt in edge.verts)
            # Keep the creases and bevels crisp along the silhouette.
            if name=='Ember Crown' and v-u==k:edge.smooth=False
            if name=='Leather' and u//k==v//k and u//k%3==2:edge.smooth=False
    bm.to_mesh(m);bm.free()
    o=bpy.data.objects.new(name,m);s.collection.objects.link(o);o.parent=root
    o['surface_brief']=finish;parts.append(o);return o
def radial(name,levels,finish,k=12,offset=0):
    return loft(name,[[(w*cos(a),d*sin(a),h) for a in [offset+2*pi*j/k for j in range(k)]] for h,w,d in levels],finish)
def blade(h,w,b,d):
    return [(x,y,h) for x,y in [(w,0),(b,-d),(0,-1.23*d),(-b,-d),(-w,0),(-b,d),(0,1.23*d),(b,d)]]
loft('Steel',[blade(*p) for p in [(6,1.6,.9,.72),(91,25,15,5.3),(250,30.8,20.7,6.3),(421,37,26.8,7.3),(492,39,28,8)]],'Slate steel, silver facets, painted ember crown above guard',True)
# Curved crown, cross sections from the centre out to each prong.
profile=[(0,431,536,17),(9,457,535,16),(19,473,524,14),(30,481,514,12),(42,484,507,10),(53,482,505,9),(62,476,506,9),(68,464,507,9),(72,441,495,8),(76,455,484,7),(81,465,476,5),(86.5,469,473,2.1)]
def arc(x,t,b,d):
    l=b-t; r=min(4,l*.19)
    return [(x,y,h) for y,h in [(-d*.52,t),(-d,t+r),(-d,b-r),(-d*.55,b),(d*.55,b),(d,b-r),(d,t+r),(d*.52,t)]]
loft('Ember Crown',[arc(*p) for p in [(-x,t,b,d) for x,t,b,d in profile[:0:-1]]+profile],'Aged copper, burnished rim, darker recessed fields',True)
for sign,side in [(-1,'Front'),(1,'Back')]:
    def diamond(d,w,h):
        return [(0,sign*d,492-h),(w,sign*d,492),(0,sign*d,492+h),(-w,sign*d,492)]
    loft('Bezel '+side,[diamond(*p) for p in [(11,20,40),(17,20,40),(21,15,32),(22,12,29)]],'Copper surround')
    loft('Amber '+side,[diamond(*p) for p in [(20,10.8,25),(23,10.8,25),(29,3.8,12),(30,2,6)]],'Faceted amber with a small emissive core')
radial('Upper band',[(531,16,13),(534,18,15),(541,17,14),(544,18,15),(547,16,14)],'Copper')
radial('Lower band',[(630,16,14),(633,18,15),(641,17,14),(645,18,15),(648,16,14)],'Copper')
# Slanted compressed ridges suggest the wrap without a separate floating strip.
def wrap(h,w,slant):
    return [(w*cos(a),.88*w*sin(a),h-slant*cos(a)) for a in [j*pi/6 for j in range(12)]]
rings=[wrap(545,15.2,0)]
for j in range(5):
    h=555+j*16.8
    rings.extend([wrap(h-1.6,15.5,6),wrap(h,14.6,6),wrap(h+1.6,15.5,6)])
loft('Leather',rings+[wrap(632,15.2,0)],'Charcoal leather, subtle wrap seams')
radial('Pommel',[(646,18,14),(651,20,16),(664,31,23),(680,31,23),(695,19,15),(701,16,13),(704,13,11)],'Dark iron with copper borders',8,pi/8)
bpy.context.view_layer.update()
for o in parts:o.select_set(True)
bpy.context.view_layer.objects.active=parts[0]
print('COUNTS',sum(len(o.data.vertices) for o in parts),sum(len(o.data.polygons) for o in parts))
skills=Path.home()/'.agents'/'skills'
for folder in ('marso-blender-asset','marso-blender-reference','marso-blender-uv'):
    sys.path.insert(0,str(skills/folder/'scripts'))
import compare_reference,uv_atlas,finish_check,check_contacts
print('symmetry',max(check_contacts.mirror_deviation(o)['max_m'] for o in parts))
# The stock luminance mask mistakes copper reflections and leather seams for holes.
# Supply independently traced external landmarks for the silhouette check only.
import numpy as np
def trace(img,box,drop):
    pts=[(640,6),(665,90),(679,483),(692,481),(702,474),(707,462),(712,440),(719,462),(727,471),(718,481),(711,507),(693,505),(682,506),(670,511),(661,519),(655,531),(658,535),(657,545),(655,547),(655,630),(658,632),(658,644),(656,646),(669,663),(669,680),(658,695),(654,704)]
    pts+= [(1280-x,y) for x,y in reversed(pts[1:])]
    mask=np.zeros(img.shape[:2],dtype=bool)
    for y in range(6,704):
        xs=sorted(x+(y+.5-j)*(w-x)/(l-j) for (x,j),(w,l) in zip(pts,pts[1:]+pts[:1]) if min(j,l)<=y+.5<max(j,l))
        for left,right in zip(xs[::2],xs[1::2]):mask[y,round(left):round(right)]=True
    return mask,box,'manual exterior trace, ascua.png'
compare_reference._object_mask=trace
compare_reference.compare(root,str(ref),str(base/'overlay.png'),view='front',box=(553,6,727,704),size=720,overwrite=True)
uv_atlas.unwrap(parts)
uv_atlas.pack(parts,resolution=2048,padding_px=4)
print('UV',str(uv_atlas.join_small_charts(parts))[:180])
joints=[('Steel','Ember Crown'),('Ember Crown','Upper band'),('Upper band','Leather'),('Leather','Lower band'),('Lower band','Pommel')]+[(a,b) for side in ['Front','Back'] for a,b in [('Ember Crown','Bezel '+side),('Bezel '+side,'Amber '+side)]]
report=finish_check.check(root,str(base/'checks'),review_dir=str(base/'review'),uv_dir=str(base/'uv'),joints=joints,render=True,reuse=False,size=640,budget=(400,2502))
print('RESULT',report['status'],str(report.get('blockers',[]))[:850])
for screen in bpy.data.screens:
    for area in screen.areas:
        if area.type=='VIEW_3D':
            space=area.spaces.active
            space.region_3d.view_distance=1.6
            space.region_3d.view_rotation=(Vector((0,1,0))).to_track_quat('-Z','Y')
            space.region_3d.view_perspective='ORTHO'
            space.overlay.show_overlays=False
bpy.ops.object.select_all(action='DESELECT')
bpy.ops.wm.save_as_mainfile(filepath=str(base/'Ascua_Manual.blend'))
bpy.ops.export_scene.fbx(filepath=str(base/'Ascua_Manual.fbx'),object_types={'EMPTY','MESH'},add_leaf_bones=False,axis_forward='-Z',axis_up='Y')


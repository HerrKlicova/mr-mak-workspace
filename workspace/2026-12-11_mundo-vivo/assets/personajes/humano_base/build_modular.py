"""T-012. Run in Blender 5.2 from this directory. Pass the Unity checkout after --."""
import bpy,bmesh,sys,json,math
from pathlib import Path
from mathutils import Vector
base=Path(__file__).parent.resolve()
out=Path(sys.argv[sys.argv.index('--')+1])/'Assets/unity-ready/humano_base'
out.mkdir(parents=True,exist_ok=True)
def ease(x):
    x=max(0,min(1,x))
    return x*x*(3-2*x)
def chain(x,names,joints):
    for i,(center,width) in enumerate(joints):
        if x<center+width:
            t=ease(.5+.5*(x-center)/width)
            return {names[i]:1-t,names[i+1]:t}
    return {names[-1]:1}
def weights(v):
    x,y,z=v
    s='_L' if x>=0 else '_R'
    u=abs(x)
    if 1.3<z<1.53 and u>.14:
        # A two-bone linear blend collapses at the hinge. Use a third frame
        # at half rotation, with identical weights on both sides of the cut.
        if abs(u-.568)<.102:
            a=ease(abs(u-.568)/.102)
            return {'ElbowSupport'+s:1-a,('UpperArm' if u<.568 else 'LowerArm')+s:a}
        w=chain(u,['Chest','Shoulder'+s,'UpperArm'+s,'LowerArm'+s,'Hand'+s],[(.171,.036),(.254,.055),(.568,.078),(.824,.047)])
        f=ease((z-1.30)/.072) if u<.235 else 1
        w={k:a*f for k,a in w.items()}
        w['Chest']=w.get('Chest',0)+1-f
        return w
    if z<1.035:
        w=chain(-z,['Hips','UpperLeg'+s,'LowerLeg'+s,'Foot'+s],[(-.922,.097),(-.535,.076),(-.109,.054)])
        if 'Foot'+s in w:
            toes=w['Foot'+s]*ease((-y-.063)/.08)
            w['Foot'+s]-=toes;w['Toes'+s]=toes
        return w
    return chain(z,['Hips','Spine','Chest','Neck','Head'],[(1.09,.055),(1.24,.073),(1.50,.056),(1.583,.042)])
def classify(v):
    x,y,z=v;u=abs(x)
    side='_L' if x>0 else '_R'
    if z>1.235 and u>.239:
        return ('Hand' if u>.824 else 'Forearm' if u>.568 else 'Arm')+side
    if z<.815:
        return ('Foot' if z<.104 else 'Shin' if z<.535 else 'Thigh')+side
    return 'Torso'
def grips(obj,tag):
    sign=1 if obj.name.endswith('_L') else -1
    female=tag=='Humana'
    offset=(.016 if sign>0 else .009) if female else 0
    obj.shape_key_add(name='Basis')
    for mode,radius in [('Handle',.032),('Spoon',.022),('Support',.122),('Pickup',.048)]:
        key=obj.shape_key_add(name=mode,from_mix=False)
        key.value=0.0
        for v in key.data:
            p=v.co;x=p.x*sign
            if x<.85:continue
            t=ease((x-.85)/.051)
            thumb=(1-ease((p.y+(.046 if not female else .037))/.017))*(1-ease((x-(.913 if not female else .897))/.019))
            p.z-=offset*t
            if thumb>0:
                w=thumb*ease((x-.85)/.044)
                p.z-=w*(.012 if mode=='Support' else .032)
                p.y+=w*(.049 if mode=='Spoon' else .034)
                p.x+=sign*w*(.011 if mode!='Support' else .004)
            p.y-=(p.y-(.022 if female else .007))*t*(.09 if mode=='Support' else .27)*(1-thumb)
            if x<.898:continue
            length=x-.898
            angle=length/radius
            if mode=='Spoon':angle=min(3.43,angle)
            z=1.407-(.009 if mode=='Spoon' else 0)
            if mode=='Spoon':p.z-=.009*t*(1-thumb)
            rad=max(radius*.57,radius+p.z-z)
            p.x=sign*(.898+rad*math.sin(angle))
            p.z=z-radius+rad*math.cos(angle)
def build(tag):
    bpy.ops.wm.open_mainfile(filepath=str(base/(tag+'_HeadP2.blend')))
    bpy.context.preferences.filepaths.save_version=0
    s=bpy.context.scene
    o=bpy.data.objects[tag+'_Body'];head=bpy.data.objects[tag+'_HeadP2']
    o.hide_set(False);o.hide_render=False
    with bpy.data.libraries.load(str(base.parent/'soldado_hald/Hald_Rig.blend')) as (src,dst):
        dst.objects=['Humano']
    rig=dst.objects[0];s.collection.objects.link(rig)
    rig.animation_data_clear();rig.data.animation_data_clear()
    bpy.context.view_layer.objects.active=rig;rig.select_set(True)
    bpy.ops.object.mode_set(mode='EDIT')
    for bone in list(rig.data.edit_bones):
        if bone.name.startswith('DYN_'):rig.data.edit_bones.remove(bone)
    for suffix in ('_L','_R'):
        lower=rig.data.edit_bones['LowerArm'+suffix]
        helper=rig.data.edit_bones.new('ElbowSupport'+suffix)
        helper.head=lower.head;helper.tail=lower.head+(lower.tail-lower.head)*.24
        helper.roll=lower.roll;helper.parent=lower.parent
    bpy.ops.object.mode_set(mode='OBJECT')
    for pb in rig.pose.bones:pb.matrix_basis.identity()
    for suffix in ('_L','_R'):
        c=rig.pose.bones['ElbowSupport'+suffix].constraints.new('COPY_ROTATION')
        c.target=rig;c.subtarget='LowerArm'+suffix;c.influence=.5
        c.owner_space=c.target_space='WORLD'
    rig.show_in_front=False
    for part,role in [(o,'Body'),(head,'Head')]:
        mat=part.active_material;mat.name='M_'+tag+'_'+role
        tex=next(n for n in mat.node_tree.nodes if n.type=='TEX_IMAGE')
        data=tex.image.packed_file.data
        ext='.png' if data.startswith(b'\x89PNG') else '.jpg'
        file=out/('T_'+tag+'_'+role+ext);file.write_bytes(data)
        tex.image.filepath_raw=str(file)
        part.vertex_groups.clear()
    # Align both extremities to Hald's bind axes while leaving the collar unchanged.
    for v in o.data.vertices:
        x,y,z=v.co;u=abs(x)
        if z>1.29 and u>.195:
            t=ease((u-.195)/.22)
            v.co.y-=t*(.058-.046*ease((u-.57)/.31))
            v.co.z+=t*(.006+.026*ease((u-.54)/.34))
        if z<.91:
            t=ease((.91-z)/.76)
            v.co.x-=math.copysign(t*(.046 if tag=='Humano' else .032),x)
            v.co.y-=.036*t
    m=o.data;b=bmesh.new();b.from_mesh(m)
    # Refine only the sparse hinge area before generating the shared cut.
    edges=[e for e in b.edges if any(abs(abs(v.co.x)-.568)<.106 and v.co.z>1.3 for v in e.verts)]
    bmesh.ops.subdivide_edges(b,edges=edges,cuts=2,use_grid_fill=True)
    band=[v for v in b.verts if abs(abs(v.co.x)-.568)<.097 and v.co.z>1.3]
    bmesh.ops.smooth_vert(b,verts=band,factor=.28,use_axis_x=True,use_axis_y=True,use_axis_z=True)
    for k,levels in [(2,[.815,.535,.104]),(0,[-.824,-.568,-.239,.239,.568,.824])]:
        for level in levels:
            origin=[0.]*3;normal=[0.]*3;origin[k]=level;normal[k]=1
            geom=list(b.verts)+list(b.edges)+list(b.faces)
            if k==0:geom=[e for e in geom if (e.co.z if isinstance(e,bmesh.types.BMVert) else min(v.co.z for v in e.verts))>1.2]
            bmesh.ops.bisect_plane(b,geom=geom,plane_co=origin,plane_no=normal,dist=1e-7)
    b.normal_update()
    normals={tuple(v.co):v.normal.copy() for v in b.verts}
    for l in head.data.loops:
        v=head.data.vertices[l.vertex_index]
        if tuple(v.co) in normals:normals[tuple(v.co)]=head.data.corner_normals[l.index].vector.copy()
    pieces={'Head':head}
    keys=set(classify(f.calc_center_median()) for f in b.faces)
    assert len(keys)==13,keys
    for name in sorted(keys):
        a=b.copy()
        discard=[f for f in a.faces if classify(f.calc_center_median())!=name]
        bmesh.ops.delete(a,geom=discard,context='FACES')
        mesh=bpy.data.meshes.new(tag+'_'+name)
        a.to_mesh(mesh);a.free();mesh.update()
        mesh.materials.append(o.active_material)
        obj=bpy.data.objects.new(mesh.name,mesh);s.collection.objects.link(obj)
        mesh.normals_split_custom_set_from_vertices([normals[tuple(v.co)] for v in mesh.vertices])
        pieces[name]=obj
    b.free();bpy.data.objects.remove(o,do_unlink=True)
    stats={};seams={}
    for name,obj in pieces.items():
        obj.name=tag+'_'+name
        for v in obj.data.vertices:
            w=weights(v.co)
            if name=='Head':w=chain(v.co.z,['Chest','Neck','Head'],[(1.50,.056),(1.583,.042)])
            for k,val in w.items():
                if val>1e-7:
                    assert k in rig.data.bones,k
                    (obj.vertex_groups.get(k) or obj.vertex_groups.new(name=k)).add([v.index],val,'REPLACE')
            assert abs(sum(g.weight for g in v.groups)-1)<1e-5 and len(v.groups)<=4
            seams.setdefault(tuple(v.co),set()).add(name)
        obj.parent=rig;obj.modifiers.new('Humanoid','ARMATURE').object=rig
        if name.startswith('Hand_'):grips(obj,tag)
        stats[name]=len(obj.data.loop_triangles)
    from collections import Counter
    joins=Counter('+'.join(sorted(x)) for x in seams.values() if len(x)>1)
    print(tag,stats,'SEAMS',dict(joins))
    assert len(joins)>=13
    bpy.ops.object.select_all(action='DESELECT')
    for obj in [rig,*pieces.values()]:obj.select_set(True)
    for area in bpy.context.screen.areas:
        if area.type=='VIEW_3D':
            area.spaces.active.region_3d.view_location=(0,0,.9)
            area.spaces.active.region_3d.view_distance=3.0
    bpy.context.view_layer.update()
    bpy.ops.wm.save_as_mainfile(filepath=str(base/(tag+'_Modular.blend')))
    bpy.ops.export_scene.gltf(filepath=str(base/(tag+'_Modular.glb')),use_selection=True,export_animations=False)
    bpy.ops.export_scene.fbx(filepath=str(out/('SK_'+tag+'.fbx')),use_selection=True,object_types={'ARMATURE','MESH'},use_mesh_modifiers=True,axis_forward='-Z',axis_up='Y',apply_scale_options='FBX_SCALE_UNITS',bake_space_transform=True,bake_anim=False,add_leaf_bones=False,path_mode='STRIP')
    (base/(tag+'_QA.json')).write_text(json.dumps(dict(triangles=stats,seams=dict(joins),bones=list(rig.data.bones.keys())),indent=2))
for tag in ['Humana','Humano']:build(tag)


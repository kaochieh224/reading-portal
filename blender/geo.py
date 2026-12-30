import bpy, bmesh, math
from mathutils import Vector, Matrix
PARTS=[]
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True); PARTS.clear()
MATS={'marble':(.78,.75,.69),'wood':(.16,.075,.035),'brass':(.72,.5,.2),'dark':(.05,.05,.06),'cloth':(.5,.03,.04),'paper':(.86,.82,.72),'glass':(.35,.5,.95),'lamp':(1,.85,.6),'hidden':(.6,.6,.6)}
def mat(n):
    m=bpy.data.materials.get(n)
    if not m:
        m=bpy.data.materials.new(n); m.use_nodes=True
        b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*MATS[n],1)
        b.inputs['Roughness'].default_value=.55; b.inputs['Metallic'].default_value=.0
    return m
LAZY=False
def relink():
    for o in PARTS:
        if not o.users_collection: bpy.context.collection.objects.link(o)
def finish(name,me,material,bevel=0,seg=2,smooth=True,ang=32):
    ob=bpy.data.objects.new(name,me); bpy.context.collection.objects.link(ob)
    idx=[p.material_index for p in me.polygons]; me.materials.clear(); me.materials.append(mat(material)); [setattr(p,'material_index',i) for p,i in zip(me.polygons,idx)]
    if bevel:
        md=ob.modifiers.new('b','BEVEL'); md.width=bevel; md.segments=seg; md.limit_method='ANGLE'; md.angle_limit=math.radians(40); md.harden_normals=False
        dg=bpy.context.evaluated_depsgraph_get(); me2=bpy.data.meshes.new_from_object(ob.evaluated_get(dg)); ob.modifiers.clear(); ob.data=me2; me=me2
    if smooth:
        me.shade_smooth(); me.set_sharp_from_angle(angle=math.radians(ang))
    PARTS.append(ob)
    if LAZY: bpy.context.collection.objects.unlink(ob)
    return ob
def bm_mesh(bm,recalc=True):
    bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-6)
    if recalc: bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    me=bpy.data.meshes.new('m'); bm.to_mesh(me); bm.free(); return me
def box(name,x0,x1,y0,y1,z0,z1,m,bevel=.012,seg=2):
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1)
    for v in bm.verts: v.co=Vector(((x0+x1)/2+v.co.x*(x1-x0),(y0+y1)/2+v.co.y*(y1-y0),(z0+z1)/2+v.co.z*(z1-z0)))
    return finish(name,bm_mesh(bm),m,bevel,seg)
def plate(name,outer,holes,frame,d0,d1,m,bevel=.0,seg=2):
    """2D 多邊形（可挖洞）沿 frame 的第三軸由 d0 擠出到 d1。frame=(U,V,W,origin)"""
    cu=bpy.data.curves.new('c','CURVE'); cu.dimensions='2D'; cu.fill_mode='BOTH'
    for poly in [outer]+holes:
        s=cu.splines.new('POLY'); s.points.add(len(poly)-1); s.use_cyclic_u=True
        for p,(u,v) in zip(s.points,poly): p.co=(u,v,0,1)
    cu.extrude=(d1-d0)/2
    ob=bpy.data.objects.new('t',cu); bpy.context.collection.objects.link(ob)
    dg=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(ob.evaluated_get(dg)); bpy.data.objects.remove(ob)
    U,V,W,o=map(Vector,frame); mid=(d0+d1)/2
    for v in me.vertices: c=v.co.copy(); v.co=o+U*c.x+V*c.y+W*(c.z+mid)
    bm=bmesh.new(); bm.from_mesh(me); return finish(name,bm_mesh(bm),m,bevel,seg)
def lathe(name,prof,m,center=(0,0,0),segs=40,a0=0,a1=2*math.pi,smooth_ang=30):
    bm=bmesh.new(); full=abs(a1-a0-2*math.pi)<1e-6; n=segs if full else segs+1; rows=[]
    for r,z in prof:
        rows.append([bm.verts.new((center[0]+r*math.cos(a0+(a1-a0)*i/segs),center[1]+r*math.sin(a0+(a1-a0)*i/segs),center[2]+z)) for i in range(n)])
    for a,b in zip(rows,rows[1:]):
        for i in range(segs):
            j=(i+1)%n
            try: bm.faces.new((a[i],a[j],b[j],b[i]))
            except ValueError: pass
    for row,(r,z) in ((rows[0],prof[0]),(rows[-1],prof[-1])):
        if full: bm.faces.new(row)
    return finish(name,bm_mesh(bm),m,0,smooth=True,ang=smooth_ang)
def sweep(name,path,prof,m,closed=False,cap=True,ang=35):
    """path: [(point, n1, n2)]，prof: [(a,b)] → point + n1*a + n2*b"""
    bm=bmesh.new(); rows=[[bm.verts.new(Vector(p)+Vector(n1)*a+Vector(n2)*b) for a,b in prof] for p,n1,n2 in path]
    k=len(prof); seq=list(zip(rows,rows[1:]))+([(rows[-1],rows[0])] if closed else [])
    for r0,r1 in seq:
        for i in range(k): bm.faces.new((r0[i],r0[(i+1)%k],r1[(i+1)%k],r1[i]))
    if not closed: a_=bm.faces.new(rows[0]); b_=bm.faces.new(rows[-1])
    if not closed and not cap: a_.material_index=b_.material_index=1
    ob=finish(name,bm_mesh(bm),m,0,ang=ang)
    if not cap: ob.data.materials.append(mat('hidden'))
    return ob
def grid_shell(name,f,us,vs,thick,m,coffer=None,bevel=0):
    """f(u,v)->(點, 外法線)。coffer=(每格u數, 每格v數, 內縮, 深度)：做藻井"""
    bm=bmesh.new(); V=[[bm.verts.new(f(u,v)[0]) for v in vs] for u in us]; F=[]
    for i in range(len(us)-1):
        for j in range(len(vs)-1): F.append((i,j,bm.faces.new((V[i][j],V[i+1][j],V[i+1][j+1],V[i][j+1]))))
    bm.normal_update()
    c0=f((us[0]+us[-1])/2,(vs[0]+vs[-1])/2)
    if coffer:
        ku,kv,ins,dep=coffer; cells={}
        for i,j,fa in F: cells.setdefault((i//ku,j//kv),[]).append(fa)
        for fs in cells.values():
            for step in range(2):
                r=bmesh.ops.inset_region(bm,faces=fs,thickness=ins*(1 if step==0 else .22),depth=0,use_even_offset=True,use_boundary=True)
                n=sum((fa.normal for fa in fs),Vector())
                sgn=1 if n.dot(c0[1])>0 else -1
                vs_=set(v for fa in fs for v in fa.verts)
                nv={v:sum((fa.normal for fa in v.link_faces if fa in fs),Vector()).normalized() for v in vs_}
                for v in vs_: v.co+=nv[v]*sgn*dep/2
    shell(bm,V,lambda i,j:f(us[i],vs[j])[1],thick,lambda i,j:f(us[i],vs[j])[0])
    me=bm_mesh(bm,recalc=False); ob=finish(name,me,m,bevel); ob.data.materials.append(mat('hidden')); return ob
def shell(bm,V,nrm,t,pt):
    """外殼：乾淨的偏移曲面＋邊緣封板，標成 hidden，烘焙輸出時移除"""
    I,J=len(V),len(V[0]); W=[[bm.verts.new(pt(i,j)+nrm(i,j)*t) for j in range(J)] for i in range(I)]
    fs=[bm.faces.new((W[i][j],W[i][j+1],W[i+1][j+1],W[i+1][j])) for i in range(I-1) for j in range(J-1)]
    lp=[(i,0) for i in range(I)]+[(I-1,j) for j in range(1,J)]+[(i,J-1) for i in range(I-2,-1,-1)]+[(0,j) for j in range(J-2,0,-1)]
    for (a,b),(c,d) in zip(lp,lp[1:]+lp[:1]): fs.append(bm.faces.new((V[a][b],W[a][b],W[c][d],V[c][d])))
    for q in fs: q.material_index=1
def arc(cx,cy,r,a0,a1,n): return [(cx+r*math.cos(a0+(a1-a0)*i/n),cy+r*math.sin(a0+(a1-a0)*i/n)) for i in range(n+1)]

def glyphs(txt,cx,y,zc,size,pitch,font,m='brass',depth=.07):
    from fontTools.ttLib import TTFont
    from fontTools.pens.recordingPen import DecomposingRecordingPen
    f=TTFont(font); gs=f.getGlyphSet(); cm=f.getBestCmap(); k=size/f['head'].unitsPerEm
    for i,ch in enumerate(txt):
        pen=DecomposingRecordingPen(gs); gs[cm[ord(ch)]].draw(pen); cs=[];c=[]
        for op,a in pen.value:
            if op=='moveTo': c=[a[0]]
            elif op=='lineTo': c.append(a[0])
            elif op=='curveTo':
                p0=c[-1];p1,p2,p3=a
                for s in range(1,5):
                    t=s/4;u=1-t; c.append(tuple(u**3*p0[q]+3*u*u*t*p1[q]+3*u*t*t*p2[q]+t**3*p3[q] for q in(0,1)))
            elif op=='closePath':
                if math.dist(c[0],c[-1])<1e-6: c.pop()
                cs.append(c)
        xs=[p[0] for c in cs for p in c]; ys=[p[1] for c in cs for p in c]; mx,my=(min(xs)+max(xs))/2,(min(ys)+max(ys))/2
        P=[[((p[0]-mx)*k,(p[1]-my)*k) for p in c] for c in cs]
        plate('letter%d'%i,P[0],P[1:],((1,0,0),(0,0,1),(0,-1,0),(cx+(i-(len(txt)-1)/2)*pitch,y,zc)),-.015,depth,m,0)

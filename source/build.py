"""Rebuilds Rag paper.blend.

Run from the repository folder:
    blender -b --factory-startup --python-exit-code 1 -P source/build.py
"""
import bpy, os
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.environ.get('OUT', os.path.dirname(HERE))
MATERIALS = [('New rag paper', .08, .75), ('Rag paper', .38, .75), ('Old rag paper', .85, .75), ('Smooth rag paper', .30, 0.)]   # name, age, how clearly the wires of the mould show. Smooth paper was made on woven wire, which leaves no lines
PAPER = (.735, .672, .545)   # new paper made from linen rags was cream, not white
INK = (.0115, .0080, .0058)   # iron gall ink, a few years old


def make(name,T=None):   # short names for adding nodes, in a new material or in a node group
    m=None
    if T is None: m=bpy.data.materials.new(name); T=m.node_tree
    N=T.nodes; L=T.links.new; b=N.get('Principled BSDF'); x=[0]
    class K: pass
    k=K(); k.m,k.b,k.L,k.N=m,b,L,N
    def n(t,**kw):
        q=N.new(('' if t.startswith('NodeGroup') else 'ShaderNode')+t); x[0]+=1; q.location=(-2400+(x[0]%8)*240,500-(x[0]//8)*330)
        for a,v in kw.items(): setattr(q,a,v)
        return q
    def put(v,s):
        if isinstance(v,(int,float)): s.default_value=v
        elif isinstance(v,tuple): s.default_value=(*v,1) if len(s.default_value)==4 else v
        else: L(v,s)
    def math(op,*a,clamp=False):
        q=n('Math',operation=op,use_clamp=clamp); [put(v,q.inputs[i]) for i,v in enumerate(a)]; return q.outputs[0]
    def rng(v,a,c,d,e): q=n('MapRange'); [put(w,q.inputs[i]) for i,w in enumerate((v,a,c,d,e))]; return q.outputs[0]
    def mix(f,a,c,mode='MIX'): q=n('Mix',data_type='RGBA',blend_type=mode); put(f,q.inputs[0]); put(a,q.inputs[6]); put(c,q.inputs[7]); return q.outputs[2]
    def att(a): q=n('Attribute',attribute_name=a); return q.outputs[2]
    def noise(v,sc,det=4,r=.6): q=n('TexNoise'); put(v,q.inputs['Vector']); q.inputs['Scale'].default_value=sc; q.inputs['Detail'].default_value=det; q.inputs['Roughness'].default_value=r; return q.outputs[0]
    def mp(v,rot,sc): q=n('Mapping'); put(v,q.inputs[0]); q.inputs[2].default_value=(0,0,rot); q.inputs[3].default_value=sc; return q.outputs[0]
    def hsv(c,s,v): q=n('HueSaturation'); q.inputs['Saturation'].default_value=s; q.inputs['Value'].default_value=v; put(c,q.inputs['Color']); return q.outputs[0]
    def bump(h,dist,st=1.,nrm=None):
        q=n('Bump'); q.inputs['Strength'].default_value=st; q.inputs['Distance'].default_value=dist; put(h,q.inputs['Height'])
        if nrm is not None: L(nrm,q.inputs['Normal'])
        return q.outputs[0]
    k.n,k.put,k.math,k.rng,k.mix,k.att,k.noise,k.mp,k.hsv,k.bump=n,put,math,rng,mix,att,noise,mp,hsv,bump
    k.ob=n('TexCoord').outputs['Object']; k.uv=n('UVMap',uv_map='UVMap').outputs[0]; return k


def sockets(g):
    def S(n,t,d=None,out=False,tip='',top=1.):
        s=g.interface.new_socket(n,in_out='OUTPUT' if out else 'INPUT',socket_type='NodeSocket'+t); s.description=tip
        if d is not None: s.default_value=d
        if t=='Float' and not out: s.min_value,s.max_value,s.subtype=0,top,'FACTOR'
        return s
    return S
def sums(k):
    M=k.math; mul=lambda a,*r:mul(M('MULTIPLY',a,r[0]),*r[1:]) if r else a; add=lambda a,*r:add(M('ADD',a,r[0]),*r[1:]) if r else a; return M,mul,add,(lambda *a:M('SUBTRACT',*a)),(lambda c,t:k.mix(1.,c,t,'MULTIPLY')),(lambda v:M('MINIMUM',M('MAXIMUM',v,0.),1.))


def paper():
    """The paper itself, as a node group, so other materials can draw or print on it."""
    g=bpy.data.node_groups.new('Rag paper','ShaderNodeTree'); S=sockets(g); S('Paper colour','Color',(*PAPER,1)); S('Age','Float',.38,tip='Yellowed, with brown spots and darker edges'); S('Mould lines','Float',.75,tip='Fine lines from the wires of the mould, with a wider line every 25 mm'); S('Roughness of the felt','Float',.5,tip='Texture from the woollen felts it was pressed between')
    S('Color','Color',out=True); S('Roughness','Float',out=True); S('Normal','Vector',out=True); k=make('',g); i=k.n('NodeGroupInput').outputs; o=k.n('NodeGroupOutput').inputs; M,mul,add,sub,tint,cl=sums(k); age=i['Age']
    own=k.n('ObjectInfo').outputs['Random']; sh=k.n('CombineXYZ'); k.put(mul(own,13.),sh.inputs[0]); k.put(mul(own,29.),sh.inputs[1]); v=k.n('VectorMath',operation='ADD'); k.put(k.uv,v.inputs[0]); k.put(sh.outputs[0],v.inputs[1]); p=v.outputs[0]; q=k.n('SeparateXYZ'); k.put(p,q.inputs[0]); x,y=q.outputs[0],q.outputs[1]
    wob=mul(sub(k.noise(p,9,2),.5),.0016); laid=M('SINE',mul(add(y,wob),5027.)); laid=add(.5,mul(laid,.5)); near=M('ABSOLUTE',sub(M('FRACT',M('DIVIDE',add(x,wob),.0252)),.5)); chain=k.rng(near,.0,.035,1.,0.); shade=k.rng(near,0.,.20,1.,0.)   # 8 wires to a centimetre
    cloud=k.noise(p,115,5,.62); cloud2=k.noise(p,28,4,.6); felt=k.noise(p,1500,3,.6); felt2=k.noise(p,520,4,.62); weave=k.noise(k.mp(p,.6,(2600,900,1)),1,2,.6)
    c=k.mix(k.rng(cloud,.32,.68,0.,1.),tint(i['Paper colour'],(.955,.95,.935)),tint(i['Paper colour'],(1.03,1.03,1.03))); c=k.mix(mul(i['Mould lines'],add(mul(laid,.10),mul(chain,.12),mul(shade,.06))),c,tint(c,(.72,.69,.62)))
    hair=k.n('TexVoronoi',feature='F1'); bend=k.n('VectorMath',operation='MULTIPLY_ADD'); w=k.n('TexNoise'); k.put(p,w.inputs['Vector']); w.inputs['Scale'].default_value=160; k.put(w.outputs['Color'],bend.inputs[0]); k.put((.006,.006,0),bend.inputs[1]); k.put(p,bend.inputs[2]); k.put(k.mp(bend.outputs[0],.9,(60,420,1)),hair.inputs['Vector']); few=k.n('SeparateColor'); k.put(hair.outputs['Color'],few.inputs[0]); hairs=mul(k.rng(hair.outputs['Distance'],.03,.10,1.,0.),M('GREATER_THAN',few.outputs[0],.88)); c=k.mix(mul(hairs,.38),c,(.30,.25,.19))   # bits of rag that weren't beaten fine
    old=tint(c,(.83,.70,.48)); c=k.mix(cl(mul(age,k.rng(cloud2,.25,.75,.45,1.05))),c,old); fox=k.n('TexVoronoi',feature='F1'); k.put(bend.outputs[0],fox.inputs['Vector']); fox.inputs['Scale'].default_value=34; pickf=k.n('SeparateColor'); k.put(fox.outputs['Color'],pickf.inputs[0]); spot=mul(k.rng(add(fox.outputs['Distance'],mul(sub(k.noise(p,240,4),.5),.18)),.02,.15,1.,0.),M('GREATER_THAN',mul(pickf.outputs[0],age),.62)); c=k.mix(mul(spot,.40),c,tint(i['Paper colour'],(.62,.40,.20)))   # brown spots, only on old paper
    c=k.mix(mul(k.att('edge'),add(.10,mul(age,.75))),c,tint(c,(.62,.48,.32))); c=k.mix(mul(k.att('grime'),k.rng(k.noise(p,60,6,.7),.3,.7,.2,1.),.55),c,(.24,.185,.125)); line=mul(k.att('crease'),k.rng(k.noise(p,170,5,.7),.25,.6,.5,1.)); c=k.mix(mul(line,add(.22,mul(age,.45))),c,tint(c,(.52,.42,.30))); c=k.mix(mul(k.att('damp'),.6),c,tint(c,(.72,.62,.48)))
    k.put(c,o['Color']); k.put(add(.70,mul(felt2,.16),mul(k.att('crease'),.1)),o['Roughness']); f=i['Roughness of the felt']; h=add(mul(laid,i['Mould lines'],.20),mul(chain,i['Mould lines'],.35),mul(cloud,.8)); n=k.bump(h,.00013,.8); n=k.bump(add(mul(felt,f,.55),mul(weave,f,.45),mul(felt2,f,.8)),.00011,.8,n); k.put(k.bump(mul(line,-1.),.00025,.6,n),o['Normal']); return g


def ink():
    """Ink on top of paper. Give it a picture where white is ink."""
    g=bpy.data.node_groups.new('Ink on paper','ShaderNodeTree'); S=sockets(g); S('Color','Color',(*PAPER,1)); S('Roughness','Float',.8); S('Normal','Vector').hide_value=True; S('Ink','Float',0.,tip='Where the ink is, and how much. 1 is a full stroke'); S('Ink colour','Color',(*INK,1)); S('Browning','Float',.25,tip='Iron gall ink starts nearly black, and turns brown over many years'); S('Bleed','Float',.35,tip='Softer edges, where the ink ran along the fibres')
    S('Color','Color',out=True); S('Roughness','Float',out=True); S('Normal','Vector',out=True); k=make('',g); i=k.n('NodeGroupInput').outputs; o=k.n('NodeGroupOutput').inputs; M,mul,add,sub,tint,cl=sums(k); p=k.uv
    fib=k.noise(p,2600,3,.65); tooth=k.noise(p,900,4,.68); a=add(i['Ink'],mul(sub(fib,.5),i['Bleed'],.55,k.rng(i['Ink'],0.,.25,0.,1.))); a=k.rng(a,.10,.62,0.,1.); a=mul(a,k.rng(tooth,.22,.42,.72,1.)); full=k.rng(i['Ink'],.45,1.,.62,1.)   # the pen runs dry, then is dipped again
    brown=k.mix(1.,i['Ink colour'],(9.5,6.6,3.6),'MULTIPLY'); c=k.mix(cl(mul(i['Browning'],k.rng(k.noise(p,70,4),.3,.7,.5,1.2))),i['Ink colour'],brown); k.put(k.mix(mul(a,full),i['Color'],c),o['Color']); k.put(k.math('ADD',i['Roughness'],mul(a,-.16)),o['Roughness']); k.put(k.bump(mul(a,full),.00002,.5,i['Normal']),o['Normal']); return g


def sheet(name,age,lines,g):
    k=make(name); q=k.n('Group'); q.node_tree=g; q.label=q.name='Rag paper'; q.width=220; q.inputs['Age'].default_value=age; q.inputs['Mould lines'].default_value=lines; k.b.inputs['Specular IOR Level'].default_value=.22
    for a,b in(('Color','Base Color'),('Roughness','Roughness'),('Normal','Normal')): k.L(q.outputs[a],k.b.inputs[b])
    t=k.n('BsdfTranslucent'); k.L(q.outputs['Color'],t.inputs[0]); m=k.n('MixShader'); m.inputs[0].default_value=.16; k.L(k.b.outputs[0],m.inputs[1]); k.L(t.outputs[0],m.inputs[2]); k.L(m.outputs[0],k.N['Material Output'].inputs['Surface']); k.m.diffuse_color=(*PAPER,1)   # thin enough to glow against a window


def save(name):
    for m in bpy.data.materials: m.asset_mark(); m.use_fake_user = True
    bpy.context.preferences.filepaths.save_version = 0; bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, name + '.blend'), compress=True, relative_remap=True)


bpy.ops.wm.read_factory_settings(use_empty=True)
g=paper(); h=ink(); h.use_fake_user=True; h.asset_mark()
for a in MATERIALS: sheet(*a,g)
save('Rag paper'); print('MADE Rag paper', [m.name for m in bpy.data.materials], len(bpy.data.images), 'images')

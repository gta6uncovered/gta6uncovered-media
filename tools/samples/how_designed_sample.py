"""Prototype: "How [Gulf building] was designed" - the problem -> fix -> shape chain (discovery scout 2026-12-17).
Proof: architecturetimmy (TikTok, first post 27 Oct 2026): 25 videos, ~46M plays; its Atlantis The Royal (Dubai) = 6.2M.
Our own subject (The Opus, Dubai), our own mascot, our own words. Simplified massing, not to scale.
Facts on the picture: 93 m high (worldconstructionnetwork.com); void 8 storeys, 4,300 glass units, bridge 71 m up (theplan.it).
Free: pip install bpy (Cycles on CPU). Run: python3 how_designed_sample.py"""
import bpy, math, os, tempfile, addon_utils
from mathutils import Vector
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__)); tmp = tempfile.mkdtemp()
W, H = 1080, 560

def scene(stage):
    bpy.ops.wm.read_factory_settings(use_empty=True); addon_utils.enable('cycles')
    s = bpy.context.scene; s.render.engine = 'CYCLES'; s.cycles.device = 'CPU'; s.cycles.samples = 48; s.cycles.use_denoising = False
    s.render.resolution_x, s.render.resolution_y = W, H; s.view_settings.view_transform = 'Standard'
    night = stage == 3
    def mat(n, c, rough=.6, emit=0):
        m = bpy.data.materials.new(n); m.use_nodes = True; b = next(x for x in m.node_tree.nodes if x.type == 'BSDF_PRINCIPLED')
        b.inputs['Base Color'].default_value = (*c, 1); b.inputs['Roughness'].default_value = rough
        if emit: b.inputs['Emission Color'].default_value = (*c, 1); b.inputs['Emission Strength'].default_value = emit
        return m, b
    def facade(n, glass, line, sx, sz, emit=0):
        m, b = mat(n, glass, .25); t = m.node_tree; g = t.nodes.new('ShaderNodeNewGeometry'); sp = t.nodes.new('ShaderNodeSeparateXYZ')
        t.links.new(g.outputs['Position'], sp.inputs[0])
        add = t.nodes.new('ShaderNodeMath'); t.links.new(sp.outputs[0], add.inputs[0]); t.links.new(sp.outputs[1], add.inputs[1])
        def stripe(src, step, w):
            a = t.nodes.new('ShaderNodeMath'); a.operation = 'PINGPONG'; a.inputs[1].default_value = step/2; t.links.new(src, a.inputs[0])
            c = t.nodes.new('ShaderNodeMath'); c.operation = 'LESS_THAN'; c.inputs[1].default_value = w; t.links.new(a.outputs[0], c.inputs[0]); return c
        u, v = stripe(add.outputs[0], sx, .22), stripe(sp.outputs[2], sz, .38)
        mx = t.nodes.new('ShaderNodeMath'); mx.operation = 'MAXIMUM'; t.links.new(u.outputs[0], mx.inputs[0]); t.links.new(v.outputs[0], mx.inputs[1])
        mix = t.nodes.new('ShaderNodeMixRGB'); mix.inputs[1].default_value = (*glass, 1); mix.inputs[2].default_value = (*line, 1)
        t.links.new(mx.outputs[0], mix.inputs[0]); t.links.new(mix.outputs[0], b.inputs['Base Color'])
        if emit: t.links.new(mix.outputs[0], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = emit
        return m
    skin = facade('skin', (.10, .22, .32), (.80, .84, .88), 4, 4.43, .12 if night else 0)
    void = facade('void', (.10, .55, 1) if night else (.02, .10, .20), (.02, .10, .22) if night else (.22, .42, .58), 3, 3, 1.3 if night else 0)
    def add(o): s.collection.objects.link(o); return o
    def box(x, y, z, a, b, c, m):
        v = [(x+i*a, y+j*b, z+k*c) for k in (0, 1) for j in (-.5, .5) for i in (-.5, .5)]
        me = bpy.data.meshes.new('b'); me.from_pydata(v, [], [(0,2,3,1),(4,5,7,6),(0,1,5,4),(3,2,6,7),(2,0,4,6),(1,3,7,5)]); me.materials.append(m)
        return add(bpy.data.objects.new('b', me))
    def ball(x, y, z, r, m):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=r, location=(x, y, z)); o = bpy.context.object
        bpy.ops.object.shade_smooth(); o.data.materials.append(m); return o
    box(0, 0, -1, 1600, 1600, 1, mat('sand', (.10, .09, .10) if night else (.80, .66, .46), .9)[0])
    box(0, -74, 0, 1600, 30, .15, mat('road', (.04, .04, .05) if night else (.20, .20, .22), .8)[0])
    import random; random.seed(7); grey = mat('city', (.07, .08, .12) if night else (.50, .53, .56), .8)[0]
    for _ in range(34): box(random.uniform(-330, 330), random.uniform(170, 420), 0, random.uniform(18, 34), 22, random.uniform(25, 95), grey)
    main = box(0, 0, 0, 100, 67, 93, skin); main.data.materials.append(void)
    if stage >= 2:                                            # freeform hole: deformed tube, 4 floors left below, bridge left on top
        n, rings, V, F = 72, 30, [], []
        for k in range(rings):
            y = -45 + 90*k/(rings-1); q = y/45
            for i in range(n):
                a = 2*math.pi*i/n; r = 1 + .17*math.sin(2*a+.9+q*.8) + .12*math.sin(3*a-.5-q)
                V.append((-2 + 7*q + 25*r*math.cos(a)*(1+.22*q*q), y, 44 + 3*q + 20.5*r*math.sin(a)*(1+.10*q*q)))
        F = [(k*n+i, k*n+(i+1) % n, (k+1)*n+(i+1) % n, (k+1)*n+i) for k in range(rings-1) for i in range(n)] + [tuple(range(n-1, -1, -1)), tuple(range((rings-1)*n, rings*n))]
        me = bpy.data.meshes.new('cut'); me.from_pydata(V, [], F); me.materials.append(void)
        import bmesh; bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
        for p in me.polygons: p.use_smooth = True
        cut = add(bpy.data.objects.new('cut', me)); cut.hide_render = True
        mo = main.modifiers.new('h', 'BOOLEAN'); mo.operation = 'DIFFERENCE'; mo.object = cut; mo.solver = 'EXACT'; mo.material_mode = 'TRANSFER'
    # our own mascot pair (orange ball-head site worker, yellow helmet), close to the camera
    org, yel, dark = mat('o', (.95, .35, .08), .5)[0], mat('y', (1, .78, .05), .4)[0], mat('k', (.03, .03, .04), .5)[0]
    for mx_, sc in ((-78, 1.15), (-65, .8)):
        y = -175; box(mx_, y, 0, 5*sc, 3.4*sc, 8*sc, org); ball(mx_, y, 11.4*sc, 4.1*sc, mat('f', (.96, .80, .62), .6)[0])
        h = ball(mx_, y+.2, 13*sc, 4.5*sc, yel); h.scale = (1, 1, .72)
        box(mx_, y-.1, 12.2*sc, 10.4*sc, 10.4*sc, .6*sc, yel)
    sun = add(bpy.data.objects.new('sun', bpy.data.lights.new('sun', 'SUN'))); sun.data.energy = .35 if night else 3.6; sun.data.angle = .03
    sun.data.color = (.6, .7, 1) if night else (1, .93, .80); sun.rotation_euler = (math.radians(50), 0, math.radians(-38))
    w = bpy.data.worlds.new('w'); s.world = w; w.use_nodes = True; bg = next(x for x in w.node_tree.nodes if x.type == 'BACKGROUND')
    bg.inputs[0].default_value = (.03, .05, .13, 1) if night else (.36, .62, .90, 1); bg.inputs[1].default_value = .8
    cam = add(bpy.data.objects.new('cam', bpy.data.cameras.new('cam'))); s.camera = cam; cam.location = (-78, -300, 30); cam.data.lens = 39; cam.data.clip_end = 3000
    cam.rotation_euler = (Vector((-6, 0, 36)) - cam.location).to_track_quat('-Z', 'Y').to_euler()
    s.render.filepath = f'{tmp}/{stage}.png'; bpy.ops.render.render(write_still=True); return Image.open(s.render.filepath).convert('RGB')

FB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; ft = lambda n: ImageFont.truetype(FB, n)
im = Image.new('RGB', (1080, 1920), (15, 18, 24)); d = ImageDraw.Draw(im)
d.text((540, 62), 'HOW THIS DUBAI BUILDING', font=ft(52), fill='white', anchor='mm'); d.text((540, 124), 'GOT A HOLE IN IT', font=ft(58), fill=(255, 214, 60), anchor='mm')
caps = ['1  A PLAIN BLOCK, 93 M HIGH', '2  MELT 8 FLOORS OUT OF IT', '3  4,300 GLASS PANELS LIGHT UP']
for i in range(3):
    y = 176 + i*568; im.paste(scene(i+1), (0, y))
    d.text((540, y+508), caps[i], font=ft(44), fill='white', anchor='mm', stroke_width=7, stroke_fill=(15, 18, 24))
d.text((540, 1898), 'PROTOTYPE - The Opus, Dubai - simplified model, not to scale', font=ft(24), fill=(200, 205, 215), anchor='mm')
im.save(D + '/how_designed_sample_2026-12-17.png')

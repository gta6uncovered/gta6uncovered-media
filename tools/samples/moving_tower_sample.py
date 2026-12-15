"""Prototype: "Real Strange Buildings of the Gulf" - 3D how-it-works Short about a REAL odd building (night scout 2026-12-15).
Proof: thequietbuilder1 (TikTok): invented builds 1-6K plays each in Nov, then real odd buildings from 6 Dec: 1.4M / 794K / 524K.
Its 1.4M hit is recognised in its comments as Al Bahr Towers, Abu Dhabi, and never names it. We name it and explain it.
Real Blender geometry (pip install bpy, Cycles on CPU, free). Simplified massing, not a survey model.
Run: python3 moving_tower_sample.py            -> still PNG
     python3 moving_tower_sample.py clip       -> 3 s silent motion test MP4 (sun sweeps, panels close)"""
import bpy, math, sys, os, subprocess, tempfile, addon_utils
from mathutils import Vector
from PIL import Image, ImageDraw, ImageFont
addon_utils.enable('cycles')
D = os.path.dirname(os.path.abspath(__file__)); CLIP = 'clip' in sys.argv
bpy.ops.wm.read_factory_settings(use_empty=True); addon_utils.enable('cycles')
s = bpy.context.scene; s.render.engine = 'CYCLES'; s.cycles.device = 'CPU'
s.cycles.samples = 24 if CLIP else 64; s.cycles.use_denoising = False
W, H = (540, 960) if CLIP else (1080, 1920)
s.render.resolution_x, s.render.resolution_y = W, H
s.view_settings.view_transform = 'Standard'

def mat(n, c, rough=.6, metal=0):
    m = bpy.data.materials.new(n); m.use_nodes = True; b = next(x for x in m.node_tree.nodes if x.type == 'BSDF_PRINCIPLED')
    b.inputs['Base Color'].default_value = (*c, 1); b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    return m
GLASS, GOLD, SAND, CONC, ROAD, TREE = (mat('g', (.03, .16, .26), .15, .3), mat('p', (.85, .58, .25), .5), mat('s', (.78, .62, .40), .9),
    mat('c', (.72, .70, .66), .8), mat('r', (.12, .12, .14), .9), mat('t', (.10, .32, .10), .9))
def mesh(n, v, f, m):
    me = bpy.data.meshes.new(n); me.from_pydata(v, [], f); me.materials.append(m)
    o = bpy.data.objects.new(n, me); s.collection.objects.link(o); return o
def box(x, y, z, a, b, c, m):
    v = [(x+i*a, y+j*b, z+k*c) for k in (0, 1) for j in (-.5, .5) for i in (-.5, .5)]
    return mesh('b', v, [(0,1,3,2),(4,5,7,6),(0,1,5,4),(2,3,7,6),(0,2,6,4),(1,3,7,5)], m)

mesh('ground', [(-300,-300,0),(300,-300,0),(300,300,0),(-300,300,0)], [(0,1,2,3)], SAND)
mesh('road', [(-300,-34,.05),(300,-34,.05),(300,-24,.05),(-300,-24,.05)], [(0,1,2,3)], ROAD)
R, HT, N, ROWS = 9.0, 50.0, 22, 22
def rad(z): return R * (0.86 + 0.18 * math.sin(math.pi * (z / HT) * .92 + .12))
rings = [[(rad(HT*k/40)*math.cos(2*math.pi*i/48), rad(HT*k/40)*math.sin(2*math.pi*i/48), HT*k/40) for i in range(48)] for k in range(41)]
v = [p for r in rings for p in r]
f = [(k*48+i, k*48+(i+1)%48, (k+1)*48+(i+1)%48, (k+1)*48+i) for k in range(40) for i in range(48)] + [tuple(range(40*48, 41*48))]
mesh('core', v, f, GLASS)
for k in range(1, 22):                                     # floor lines
    z = HT*k/22; r = rad(z)+.05
    mesh('fl', [(r*math.cos(2*math.pi*i/48), r*math.sin(2*math.pi*i/48), z+d) for d in (0, .22) for i in range(48)],
         [(i, (i+1)%48, 48+(i+1)%48, 48+i) for i in range(48)], CONC)
import random; random.seed(4)
for _ in range(60):
    x, y = random.uniform(-130, 130), random.uniform(45, 190); h = random.uniform(6, 26); box(x, y, 0, random.uniform(8, 15), 12, h, CONC)
for _ in range(26):
    x = random.uniform(-40, 40); y = random.uniform(-22, -14); box(x, y, 0, .4, .4, 2, CONC); box(x, y, 2, 2.2, 2.2, 2, TREE)

def panels(sun_az):
    """six-sided folding units: facing the sun = unfolded (shut), in shade = folded into a star (open)"""
    V, F = [], []
    cell = 2*math.pi/N; hz = HT*.94/ROWS
    for row in range(ROWS):
        for i in range(N):
            a = (i + .5*(row % 2))*cell; z = 1.5 + (row+.5)*hz; r = rad(z) + .95
            n = Vector((math.cos(a), math.sin(a), 0)); t = Vector((-math.sin(a), math.cos(a), 0)); u = Vector((0, 0, 1))
            c = math.cos(a - sun_az); shut = min(1, max(0, (c + .05)/.55))
            S = min(r*cell/math.sqrt(3), hz/1.5)*.98; ctr = n*r + u*z
            b = len(V); V.append(ctr + n*(.15 + .75*(1-shut)))
            for q in range(12):
                an = math.pi/6*q + math.pi/6; full = S if q % 2 == 0 else S*math.cos(math.pi/6)
                k = full*(.97 if q % 2 == 0 else .30 + .67*shut); V.append(ctr + t*(k*math.cos(an)) + u*(k*math.sin(an)))
            F += [(b, b+1+q, b+1+(q+1) % 12) for q in range(12)]
    return [tuple(p) for p in V], F
V, F = panels(0); P = mesh('panels', V, F, GOLD)
sun = bpy.data.objects.new('sun', bpy.data.lights.new('sun', 'SUN')); sun.data.energy = 4.2; sun.data.angle = .02; sun.data.color = (1, .9, .74)
s.collection.objects.link(sun)
w = bpy.data.worlds.new('w'); s.world = w; w.use_nodes = True
bg = next(x for x in w.node_tree.nodes if x.type == 'BACKGROUND'); bg.inputs[0].default_value = (.30, .55, .85, 1); bg.inputs[1].default_value = .75
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); s.collection.objects.link(cam); s.camera = cam
cam.location = (6, -84, 13); cam.data.lens = 38; cam.data.sensor_fit = 'VERTICAL'; cam.data.sensor_height = 36
cam.rotation_euler = (Vector((0, 0, 28)) - cam.location).to_track_quat('-Z', 'Y').to_euler()
def setsun(az):
    v, _ = panels(az)
    for i, p in enumerate(v): P.data.vertices[i].co = p
    P.data.update(); d = Vector((math.cos(az)*.8, math.sin(az)*.8, .55)); sun.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()

FB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(im):
    k = im.width/1080; d = ImageDraw.Draw(im); ft = lambda n: ImageFont.truetype(FB, int(n*k))
    def line(y, t, size, col):
        d.text((540*k, y*k), t, font=ft(size), fill=col, anchor='mm', stroke_width=max(2, int(9*k)), stroke_fill=(15, 18, 24))
    line(215, 'THIS ABU DHABI TOWER', 66, (255, 255, 255)); line(305, 'CLOSES WHEN THE SUN HITS IT', 56, (255, 214, 60))
    line(1600, 'SUN SIDE: SHUT', 46, (255, 214, 60)); line(1665, 'SHADE SIDE: OPEN', 46, (150, 220, 255))
    d.text((540*k, 1860*k), 'PROTOTYPE - simplified model, not to scale', font=ft(28), fill=(255, 255, 255), anchor='mm')
    return im
tmp = tempfile.mkdtemp()
if not CLIP:
    setsun(math.radians(-20)); s.render.filepath = tmp + '/a.png'; bpy.ops.render.render(write_still=True)
    text(Image.open(tmp + '/a.png').convert('RGB')).save(D + '/moving_tower_sample_2026-12-15.png')
else:
    n = 45
    for i in range(n):
        setsun(math.radians(-200 + 180*i/(n-1))); s.render.filepath = f'{tmp}/{i:03d}.png'; bpy.ops.render.render(write_still=True)
        text(Image.open(s.render.filepath).convert('RGB')).save(s.render.filepath)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', '15', '-i', tmp + '/%03d.png', '-c:v', 'libx264', '-pix_fmt', 'yuv420p',
                    '-crf', '23', D + '/moving_tower_motion_2026-12-15.mp4'], check=True)

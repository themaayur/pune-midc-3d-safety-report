"""Blender 4.5 LTS world-scale (1 unit = 1 m) Cycles OptiX builder:
- Refined 100-ton motorized H-frame hydraulic press (2.85 m H x 1.65 m W x 1.15 m D)
  with rear-right hydraulic power pack, hoses, manifold, ball valve, 0-bar pressure gauge,
  light curtains, E-stop control pedestal, disconnect cabinet with LOTO hasp/padlock/DANGER tag,
  and yellow mechanical die safety prop block.
- Articulated 1.72 m factory worker character (PPE: hard hat, safety visor, hi-vis vest,
  reflective stripes, gloves, boots) with 5-beat LOTO story animation (336 frames @ 24 fps).
- Optional orthographic silhouette background reference planes (--ref-front, --ref-side).
- Cycles OptiX GPU (NVIDIA GeForce RTX 3060) + OpenImageDenoise + AgX color management.

Usage (Windows PowerShell):
    blender.exe --background --python workflow\\scripts\\build_press_scene_bpy.py
    blender.exe --background --python workflow\\scripts\\build_press_scene_bpy.py -- --benchmark-only
    blender.exe --background --python workflow\\scripts\\build_press_scene_bpy.py -- --render-story
    blender.exe --background --python workflow\\scripts\\build_press_scene_bpy.py -- --ref-front front.png --ref-side side.png
"""

from __future__ import annotations

import math
import sys
import time
from pathlib import Path

import bpy
from mathutils import Vector

ROOT_DIR = Path(__file__).resolve().parent.parent.parent
ASSETS_DIR = ROOT_DIR / "assets" / "images"
WORKFLOW_OUT = ROOT_DIR / "workflow" / "output"
STORY_FRAMES_DIR = WORKFLOW_OUT / "story_frames"

HERO_PNG = ASSETS_DIR / "blender_press_render.png"
STORY_PNG = ASSETS_DIR / "blender_worker_story_frame.png"
LOTO_PNG = ASSETS_DIR / "blender_press_loto_frame.png"
BLEND_OUT = WORKFLOW_OUT / "hydraulic_press_loto.blend"


def parse_args() -> dict[str, object]:
    opts: dict[str, object] = {
        "benchmark_only": False,
        "render_story": False,
        "ref_front": None,
        "ref_side": None,
        "story_samples": 24,
        "still_samples": 64,
    }
    if "--" not in sys.argv:
        return opts
    extra = sys.argv[sys.argv.index("--") + 1 :]
    i = 0
    while i < len(extra):
        arg = extra[i]
        if arg == "--benchmark-only":
            opts["benchmark_only"] = True
        elif arg == "--render-story":
            opts["render_story"] = True
        elif arg == "--ref-front" and i + 1 < len(extra):
            opts["ref_front"] = extra[i + 1]
            i += 1
        elif arg == "--ref-side" and i + 1 < len(extra):
            opts["ref_side"] = extra[i + 1]
            i += 1
        elif arg == "--story-samples" and i + 1 < len(extra):
            opts["story_samples"] = int(extra[i + 1])
            i += 1
        elif arg == "--still-samples" and i + 1 < len(extra):
            opts["still_samples"] = int(extra[i + 1])
            i += 1
        i += 1
    return opts


def clear_scene() -> None:
    bpy.ops.wm.read_factory_settings(use_empty=True)


def get_or_create_collection(name: str) -> bpy.types.Collection:
    if name in bpy.data.collections:
        return bpy.data.collections[name]
    col = bpy.data.collections.new(name)
    bpy.context.scene.collection.children.link(col)
    return col


def link_to(obj: bpy.types.Object, col: bpy.types.Collection) -> bpy.types.Object:
    for existing in list(obj.users_collection):
        existing.objects.unlink(obj)
    col.objects.link(obj)
    return obj


def set_hierarchy_visibility(obj: bpy.types.Object, hide: bool, frame: int | None = None) -> None:
    targets = [obj] + list(obj.children_recursive)
    for t in targets:
        t.hide_render = hide
        if frame is not None:
            t.keyframe_insert(data_path="hide_render", frame=frame)


def set_bsdf(bsdf: bpy.types.Node, names: tuple[str, ...], val) -> None:
    for n in names:
        if n in bsdf.inputs:
            bsdf.inputs[n].default_value = val
            return


def make_mat(
    name: str,
    color: tuple[float, float, float, float],
    metallic: float = 0.0,
    roughness: float = 0.45,
    coat: float = 0.0,
    emission: tuple[float, float, float, float] | None = None,
    emission_strength: float = 0.0,
    transmission: float = 0.0,
    alpha: float = 1.0,
) -> bpy.types.Material:
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    set_bsdf(bsdf, ("Base Color",), color)
    set_bsdf(bsdf, ("Metallic",), metallic)
    set_bsdf(bsdf, ("Roughness",), roughness)
    if coat > 0.0:
        set_bsdf(bsdf, ("Coat Weight", "Clearcoat"), coat)
        set_bsdf(bsdf, ("Coat Roughness", "Clearcoat Roughness"), 0.14)
    if emission is not None and emission_strength > 0.0:
        set_bsdf(bsdf, ("Emission Color", "Emission"), emission)
        set_bsdf(bsdf, ("Emission Strength",), emission_strength)
    if transmission > 0.0:
        set_bsdf(bsdf, ("Transmission Weight", "Transmission"), transmission)
    if alpha < 1.0:
        set_bsdf(bsdf, ("Alpha",), alpha)
    return mat


def make_hazard_stripe_mat() -> bpy.types.Material:
    name = "Mat_Hazard_Stripes"
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    tc = nt.nodes.new("ShaderNodeTexCoord")
    mp = nt.nodes.new("ShaderNodeMapping")
    wv = nt.nodes.new("ShaderNodeTexWave")
    rmp = nt.nodes.new("ShaderNodeValToRGB")
    mp.inputs["Rotation"].default_value = (0.0, 0.0, math.radians(45.0))
    wv.wave_type = "BANDS"
    wv.bands_direction = "X"
    wv.inputs["Scale"].default_value = 3.8
    rmp.color_ramp.interpolation = "CONSTANT"
    rmp.color_ramp.elements[0].position = 0.0
    rmp.color_ramp.elements[0].color = (0.025, 0.028, 0.032, 1.0)
    rmp.color_ramp.elements[1].position = 0.5
    rmp.color_ramp.elements[1].color = (0.94, 0.65, 0.02, 1.0)
    set_bsdf(bsdf, ("Roughness",), 0.36)
    nt.links.new(tc.outputs["Object"], mp.inputs["Vector"])
    nt.links.new(mp.outputs["Vector"], wv.inputs["Vector"])
    nt.links.new(wv.outputs["Fac"], rmp.inputs["Fac"])
    nt.links.new(rmp.outputs["Color"], bsdf.inputs["Base Color"])
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return mat


def make_floor_mat() -> bpy.types.Material:
    name = "Mat_Epoxy_Floor"
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    bsdf = nt.nodes.get("Principled BSDF")
    tc = nt.nodes.new("ShaderNodeTexCoord")
    noise = nt.nodes.new("ShaderNodeTexNoise")
    rmp = nt.nodes.new("ShaderNodeValToRGB")
    rmp_r = nt.nodes.new("ShaderNodeValToRGB")
    bump = nt.nodes.new("ShaderNodeBump")
    noise.inputs["Scale"].default_value = 14.0
    noise.inputs["Detail"].default_value = 6.0
    noise.inputs["Roughness"].default_value = 0.55
    rmp.color_ramp.elements[0].position = 0.25
    rmp.color_ramp.elements[0].color = (0.048, 0.058, 0.072, 1.0)
    rmp.color_ramp.elements[1].position = 0.80
    rmp.color_ramp.elements[1].color = (0.092, 0.108, 0.128, 1.0)
    rmp_r.color_ramp.elements[0].color = (0.34, 0.34, 0.34, 1.0)
    rmp_r.color_ramp.elements[1].color = (0.58, 0.58, 0.58, 1.0)
    bump.inputs["Strength"].default_value = 0.04
    nt.links.new(tc.outputs["Object"], noise.inputs["Vector"])
    nt.links.new(noise.outputs["Fac"], rmp.inputs["Fac"])
    nt.links.new(rmp.outputs["Color"], bsdf.inputs["Base Color"])
    nt.links.new(noise.outputs["Fac"], rmp_r.inputs["Fac"])
    nt.links.new(rmp_r.outputs["Color"], bsdf.inputs["Roughness"])
    nt.links.new(noise.outputs["Fac"], bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    return mat


def build_materials() -> dict[str, bpy.types.Material]:
    return {
        "floor": make_floor_mat(),
        "hazard_stripes": make_hazard_stripe_mat(),
        "frame_blue": make_mat("Mat_Frame_SlateBlue", (0.09, 0.19, 0.28, 1.0), metallic=0.38, roughness=0.34, coat=0.28),
        "frame_dark": make_mat("Mat_Frame_DarkSteel", (0.055, 0.066, 0.080, 1.0), metallic=0.58, roughness=0.38),
        "panel_light": make_mat("Mat_Cabinet_LightGrey", (0.54, 0.58, 0.62, 1.0), metallic=0.20, roughness=0.32, coat=0.22),
        "machined_steel": make_mat("Mat_Machined_Steel", (0.50, 0.54, 0.58, 1.0), metallic=0.94, roughness=0.24),
        "chrome": make_mat("Mat_Chrome", (0.88, 0.90, 0.93, 1.0), metallic=1.0, roughness=0.07),
        "brass": make_mat("Mat_Brass", (0.84, 0.62, 0.18, 1.0), metallic=0.96, roughness=0.22),
        "motor_blue": make_mat("Mat_Motor_Blue", (0.04, 0.22, 0.44, 1.0), metallic=0.45, roughness=0.34, coat=0.2),
        "iso_yellow": make_mat("Mat_ISO_Yellow", (0.94, 0.64, 0.02, 1.0), metallic=0.06, roughness=0.28, coat=0.3),
        "iso_red": make_mat("Mat_ISO_Red", (0.80, 0.05, 0.05, 1.0), metallic=0.06, roughness=0.28, coat=0.32),
        "iso_green": make_mat("Mat_ISO_Green", (0.04, 0.56, 0.20, 1.0), metallic=0.06, roughness=0.30, coat=0.25),
        "white_tag": make_mat("Mat_White_Tag", (0.92, 0.93, 0.94, 1.0), roughness=0.46),
        "rubber": make_mat("Mat_Rubber", (0.022, 0.025, 0.028, 1.0), roughness=0.62),
        "hose": make_mat("Mat_Hydraulic_Hose", (0.03, 0.032, 0.036, 1.0), metallic=0.1, roughness=0.52),
        "glass_guard": make_mat("Mat_Polycarb_Guard", (0.55, 0.78, 0.88, 1.0), roughness=0.08, transmission=0.72, alpha=0.35),
        "hmi": make_mat("Mat_HMI", (0.03, 0.10, 0.14, 1.0), roughness=0.14, emission=(0.06, 0.74, 0.82, 1.0), emission_strength=2.4),
        "glow_red": make_mat("Mat_Glow_Red", (0.95, 0.12, 0.06, 1.0), roughness=0.2, emission=(1.0, 0.14, 0.06, 1.0), emission_strength=4.5),
        "glow_amber": make_mat("Mat_Glow_Amber", (0.98, 0.66, 0.05, 1.0), roughness=0.2, emission=(1.0, 0.66, 0.05, 1.0), emission_strength=4.0),
        "glow_green": make_mat("Mat_Glow_Green", (0.08, 0.90, 0.34, 1.0), roughness=0.2, emission=(0.08, 0.92, 0.34, 1.0), emission_strength=4.2),
        "pinch_overlay": make_mat("Mat_Pinch_Overlay", (0.98, 0.14, 0.06, 1.0), roughness=0.25, emission=(1.0, 0.18, 0.05, 1.0), emission_strength=2.2, alpha=0.22),
        "pinch_wire": make_mat("Mat_Pinch_Wire", (1.0, 0.42, 0.04, 1.0), emission=(1.0, 0.45, 0.04, 1.0), emission_strength=4.0),
        "beam_red": make_mat("Mat_Curtain_Beam", (1.0, 0.16, 0.10, 1.0), emission=(1.0, 0.18, 0.10, 1.0), emission_strength=3.6, alpha=0.75),
        # Worker PPE materials
        "skin": make_mat("Mat_Worker_Skin", (0.56, 0.36, 0.24, 1.0), roughness=0.58),
        "shirt_navy": make_mat("Mat_Worker_Shirt", (0.06, 0.11, 0.22, 1.0), roughness=0.78),
        "pants_dark": make_mat("Mat_Worker_Pants", (0.08, 0.095, 0.12, 1.0), roughness=0.82),
        "hivis_vest": make_mat("Mat_HiVis_Vest", (0.78, 0.96, 0.04, 1.0), roughness=0.55),
        "reflective": make_mat("Mat_Reflective_Tape", (0.86, 0.90, 0.94, 1.0), metallic=0.85, roughness=0.22, emission=(0.75, 0.85, 0.92, 1.0), emission_strength=0.45),
        "helmet_yellow": make_mat("Mat_HardHat_Yellow", (0.96, 0.68, 0.02, 1.0), roughness=0.22, coat=0.45),
        "visor_glass": make_mat("Mat_Safety_Visor", (0.65, 0.86, 0.96, 1.0), roughness=0.08, transmission=0.65, alpha=0.45),
        "gloves": make_mat("Mat_Work_Gloves", (0.14, 0.16, 0.20, 1.0), roughness=0.72),
    }


def add_bevel(obj: bpy.types.Object, width: float = 0.011, segments: int = 3) -> None:
    mod = obj.modifiers.new("Bevel", "BEVEL")
    mod.width = width
    mod.segments = segments
    mod.limit_method = "ANGLE"
    mod.angle_limit = math.radians(32.0)
    bpy.context.view_layer.objects.active = obj
    bpy.ops.object.shade_smooth()
    wn = obj.modifiers.new("WeightedNormal", "WEIGHTED_NORMAL")
    wn.keep_sharp = True


def add_box(
    name: str,
    size: tuple[float, float, float],
    loc: tuple[float, float, float],
    mat: bpy.types.Material,
    col: bpy.types.Collection,
    bevel: float = 0.010,
    rot: tuple[float, float, float] = (0.0, 0.0, 0.0),
    parent: bpy.types.Object | None = None,
) -> bpy.types.Object:
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=loc, rotation=rot)
    obj = bpy.context.active_object
    obj.name = name
    obj.scale = size
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    obj.data.materials.append(mat)
    if bevel > 0.0:
        add_bevel(obj, width=bevel, segments=3)
    link_to(obj, col)
    if parent is not None:
        obj.parent = parent
    return obj


def add_cyl(
    name: str,
    radius: float,
    depth: float,
    loc: tuple[float, float, float],
    mat: bpy.types.Material,
    col: bpy.types.Collection,
    verts: int = 32,
    rot: tuple[float, float, float] = (0.0, 0.0, 0.0),
    bevel: float = 0.004,
    parent: bpy.types.Object | None = None,
) -> bpy.types.Object:
    bpy.ops.mesh.primitive_cylinder_add(vertices=verts, radius=radius, depth=depth, location=loc, rotation=rot)
    obj = bpy.context.active_object
    obj.name = name
    obj.data.materials.append(mat)
    if bevel > 0.0:
        add_bevel(obj, width=bevel, segments=2)
    else:
        bpy.ops.object.shade_smooth()
    link_to(obj, col)
    if parent is not None:
        obj.parent = parent
    return obj


def add_sphere(
    name: str,
    radius: float,
    loc: tuple[float, float, float],
    mat: bpy.types.Material,
    col: bpy.types.Collection,
    scale: tuple[float, float, float] = (1.0, 1.0, 1.0),
    parent: bpy.types.Object | None = None,
) -> bpy.types.Object:
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=16, radius=radius, location=loc)
    obj = bpy.context.active_object
    obj.name = name
    obj.scale = scale
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    obj.data.materials.append(mat)
    bpy.ops.object.shade_smooth()
    link_to(obj, col)
    if parent is not None:
        obj.parent = parent
    return obj


def add_torus(
    name: str,
    major: float,
    minor: float,
    loc: tuple[float, float, float],
    mat: bpy.types.Material,
    col: bpy.types.Collection,
    rot: tuple[float, float, float] = (0.0, 0.0, 0.0),
    parent: bpy.types.Object | None = None,
) -> bpy.types.Object:
    bpy.ops.mesh.primitive_torus_add(
        major_radius=major, minor_radius=minor, major_segments=28, minor_segments=12, location=loc, rotation=rot
    )
    obj = bpy.context.active_object
    obj.name = name
    obj.data.materials.append(mat)
    bpy.ops.object.shade_smooth()
    link_to(obj, col)
    if parent is not None:
        obj.parent = parent
    return obj


def add_hose_curve(
    name: str,
    points: list[tuple[float, float, float]],
    radius: float,
    mat: bpy.types.Material,
    col: bpy.types.Collection,
) -> bpy.types.Object:
    cdata = bpy.data.curves.new(name, type="CURVE")
    cdata.dimensions = "3D"
    cdata.bevel_depth = radius
    cdata.bevel_resolution = 6
    spl = cdata.splines.new("NURBS")
    spl.points.add(len(points) - 1)
    for idx, (x, y, z) in enumerate(points):
        spl.points[idx].co = (x, y, z, 1.0)
    spl.use_endpoint_u = True
    obj = bpy.data.objects.new(name, cdata)
    obj.data.materials.append(mat)
    return link_to(obj, col)


def add_reference_plane(img_path: str, name: str, loc: tuple[float, float, float], rot: tuple[float, float, float], height_m: float, col: bpy.types.Collection) -> None:
    p = Path(img_path)
    if not p.exists():
        print(f"[WARN] Reference image not found: {p}")
        return
    img = bpy.data.images.load(str(p))
    aspect = img.size[0] / max(1, img.size[1])
    w = height_m * aspect
    bpy.ops.mesh.primitive_plane_add(size=1.0, location=loc, rotation=rot)
    plane = bpy.context.active_object
    plane.name = name
    plane.scale = (w, height_m, 1.0)
    bpy.ops.object.transform_apply(scale=True)
    plane.hide_render = True  # Visible in viewport for silhouette tracing only!
    mat = bpy.data.materials.new(f"Mat_{name}")
    mat.use_nodes = True
    nt = mat.node_tree
    bsdf = nt.nodes.get("Principled BSDF")
    tex = nt.nodes.new("ShaderNodeTexImage")
    tex.image = img
    nt.links.new(tex.outputs["Color"], bsdf.inputs["Base Color"])
    set_bsdf(bsdf, ("Alpha",), 0.55)
    plane.data.materials.append(mat)
    link_to(plane, col)
    print(f"[OK] Loaded orthographic ref plane {name}: {p} ({w:.2f}m x {height_m:.2f}m)")


def build_floor(mats: dict[str, bpy.types.Material], col: bpy.types.Collection) -> None:
    bpy.ops.mesh.primitive_plane_add(size=40.0, location=(0.0, 0.0, 0.0))
    fl = bpy.context.active_object
    fl.name = "Workshop_Floor"
    fl.data.materials.append(mats["floor"])
    link_to(fl, col)

    # ISO 3864 yellow/black diagonal hazard perimeter border around press + power pack
    sw, sh = 0.11, 0.006
    x0, x1, y0, y1 = -1.42, 1.66, -1.42, 1.06
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    add_box("HazardBorder_Front", (x1 - x0 + sw, sw, sh), (cx, y0, sh / 2), mats["hazard_stripes"], col, bevel=0.0)
    add_box("HazardBorder_Back", (x1 - x0 + sw, sw, sh), (cx, y1, sh / 2), mats["hazard_stripes"], col, bevel=0.0)
    add_box("HazardBorder_Left", (sw, y1 - y0 - sw, sh), (x0, cy, sh / 2), mats["hazard_stripes"], col, bevel=0.0)
    add_box("HazardBorder_Right", (sw, y1 - y0 - sw, sh), (x1, cy, sh / 2), mats["hazard_stripes"], col, bevel=0.0)


def build_hydraulic_press(mats: dict[str, bpy.types.Material], col: bpy.types.Collection) -> dict[str, object]:
    """Refined 100-ton motorized H-frame press: ~2.85 m H x 1.65 m W x 1.15 m D."""
    objs: dict[str, object] = {}

    # Base foundation plate & anchor bolts
    add_box("Press_BasePlate", (1.65, 1.06, 0.09), (0.0, 0.0, 0.045), mats["frame_dark"], col, bevel=0.010)
    for sx in (-0.72, 0.72):
        for sy in (-0.43, 0.43):
            add_cyl(f"AnchorBolt_{sx:.2f}_{sy:.2f}", 0.024, 0.036, (sx, sy, 0.108), mats["machined_steel"], col, verts=6, bevel=0.002)

    # Lower bed pedestal (top at Z=0.80 m; bolster top at Z=0.90 m — exact ergonomic waist height!)
    add_box("Press_LowerBed", (1.44, 0.88, 0.71), (0.0, 0.0, 0.445), mats["frame_blue"], col, bevel=0.015)
    add_box("Press_FrontRecess", (0.94, 0.04, 0.46), (0.0, -0.435, 0.44), mats["frame_dark"], col, bevel=0.008)

    # Heavy H-frame twin uprights + side polycarbonate guards
    for side, sx in (("Left", -0.62), ("Right", 0.62)):
        add_box(f"Col_{side}_Front", (0.20, 0.24, 1.24), (sx, -0.25, 1.42), mats["frame_blue"], col, bevel=0.012)
        add_box(f"Col_{side}_Rear", (0.20, 0.24, 1.24), (sx, 0.25, 1.42), mats["frame_blue"], col, bevel=0.012)
        add_box(f"Col_{side}_TopBr", (0.20, 0.74, 0.18), (sx, 0.0, 1.95), mats["frame_blue"], col, bevel=0.010)
        add_box(f"Col_{side}_LowBr", (0.20, 0.74, 0.18), (sx, 0.0, 0.89), mats["frame_blue"], col, bevel=0.010)
        add_box(f"SideGuard_{side}_Pane", (0.014, 0.28, 0.86), (sx * 1.15, 0.0, 1.42), mats["glass_guard"], col, bevel=0.001)
        add_box(f"SideGuard_{side}_Top", (0.032, 0.34, 0.032), (sx * 1.15, 0.0, 1.87), mats["iso_yellow"], col, bevel=0.003)
        add_box(f"SideGuard_{side}_Bot", (0.032, 0.34, 0.032), (sx * 1.15, 0.0, 0.97), mats["iso_yellow"], col, bevel=0.003)

    # Upper crown (Z = 2.04 .. 2.40) + yellow trim + lifting lugs
    add_box("Press_Crown", (1.60, 0.94, 0.36), (0.0, 0.0, 2.22), mats["frame_blue"], col, bevel=0.015)
    add_box("Press_CrownYellowTrim", (1.62, 0.05, 0.065), (0.0, -0.455, 2.31), mats["iso_yellow"], col, bevel=0.005)
    add_box("Press_CrownNameplate", (0.68, 0.025, 0.13), (0.0, -0.47, 2.18), mats["frame_dark"], col, bevel=0.004)
    for sx in (-0.60, 0.60):
        add_box(f"LiftLug_{sx:.1f}", (0.06, 0.14, 0.12), (sx, 0.0, 2.46), mats["frame_dark"], col, bevel=0.008)

    # Main hydraulic cylinder (tops out at EXACTLY Z = 2.85 m!)
    add_cyl("MainCylinder_Flange", 0.22, 0.05, (0.0, 0.0, 2.425), mats["machined_steel"], col, verts=40, bevel=0.005)
    add_cyl("MainCylinder_Barrel", 0.175, 0.36, (0.0, 0.0, 2.63), mats["frame_dark"], col, verts=40, bevel=0.008)
    add_cyl("MainCylinder_Cap", 0.205, 0.04, (0.0, 0.0, 2.83), mats["machined_steel"], col, verts=40, bevel=0.005)
    for i in range(8):
        a = i * (2 * math.pi / 8)
        add_cyl(f"CylBolt_{i}", 0.014, 0.03, (0.195 * math.cos(a), 0.195 * math.sin(a), 2.455), mats["chrome"], col, verts=6, bevel=0.001)

    # Guide rods & brass bushings
    for side, sx in (("L", -0.40), ("R", 0.40)):
        add_cyl(f"GuideRod_{side}", 0.032, 0.56, (sx, -0.04, 1.80), mats["chrome"], col, verts=28, bevel=0.002)
        add_cyl(f"GuideBush_{side}", 0.054, 0.08, (sx, -0.04, 2.00), mats["brass"], col, verts=28, bevel=0.004)

    # Lower bolster (top surface Z = 0.90 m) + T-slots + lower die shoe & blank
    add_box("Lower_Bolster", (1.06, 0.78, 0.10), (0.0, 0.0, 0.85), mats["machined_steel"], col, bevel=0.007)
    for ty in (-0.24, -0.08, 0.08, 0.24):
        add_box(f"TSlot_{ty:.2f}", (1.07, 0.018, 0.016), (0.0, ty, 0.896), mats["rubber"], col, bevel=0.001)
    add_box("Lower_DieShoe", (0.64, 0.52, 0.11), (-0.06, 0.0, 0.955), mats["frame_dark"], col, bevel=0.006)
    add_box("Lower_DieBlock", (0.48, 0.36, 0.07), (-0.06, 0.0, 1.045), mats["machined_steel"], col, bevel=0.005)
    add_box("Workpiece_Blank", (0.40, 0.28, 0.012), (-0.06, 0.0, 1.086), mats["chrome"], col, bevel=0.001)

    # Moving Upper Ram Assembly (Z=1.68 open -> upper platen bottom = 1.60, upper die bottom = 1.48!)
    ram_rig = bpy.data.objects.new("Upper_Ram_Rig", None)
    ram_rig.location = (0.0, 0.0, 1.68)
    link_to(ram_rig, col)
    add_cyl("Hydraulic_PistonRod", 0.088, 0.82, (0.0, 0.0, 0.44), mats["chrome"], col, verts=36, bevel=0.003, parent=ram_rig)
    add_box("Upper_Ram_Platen", (1.04, 0.74, 0.16), (0.0, 0.0, 0.0), mats["frame_blue"], col, bevel=0.011, parent=ram_rig)
    add_box("Upper_Ram_Trim", (1.05, 0.032, 0.048), (0.0, -0.365, -0.042), mats["iso_yellow"], col, bevel=0.003, parent=ram_rig)
    add_box("Upper_DieShoe", (0.62, 0.48, 0.075), (-0.06, 0.0, -0.117), mats["frame_dark"], col, bevel=0.005, parent=ram_rig)
    add_box("Upper_DieBlock", (0.46, 0.34, 0.055), (-0.06, 0.0, -0.182), mats["machined_steel"], col, bevel=0.004, parent=ram_rig)
    objs["ram_rig"] = ram_rig

    # Hydraulic Power Pack Unit (rear-right realistic tank + electric motor + hoses!)
    px, py = 1.18, 0.44
    add_box("PowerPack_Tank", (0.58, 0.50, 0.54), (px, py, 0.27), mats["frame_dark"], col, bevel=0.010)
    add_box("PowerPack_Lid", (0.61, 0.53, 0.032), (px, py, 0.556), mats["panel_light"], col, bevel=0.005)
    add_cyl("PowerPack_Motor", 0.135, 0.36, (px - 0.08, py, 0.705), mats["motor_blue"], col, verts=28, rot=(0.0, math.radians(90.0), 0.0), bevel=0.006)
    add_cyl("PowerPack_MotorCap", 0.115, 0.06, (px - 0.28, py, 0.705), mats["frame_dark"], col, verts=24, rot=(0.0, math.radians(90.0), 0.0), bevel=0.004)
    add_cyl("PowerPack_Filter", 0.052, 0.19, (px + 0.17, py - 0.08, 0.665), mats["iso_yellow"], col, verts=20, bevel=0.004)
    add_box("PowerPack_SightGlass", (0.04, 0.02, 0.16), (px + 0.14, py - 0.255, 0.30), mats["hmi"], col, bevel=0.002)

    # Hydraulic manifold, pipes, braided hoses, ball valve & analog pressure gauge
    add_box("Hydraulic_Manifold", (0.20, 0.19, 0.22), (0.84, -0.28, 1.82), mats["machined_steel"], col, bevel=0.006)
    add_cyl("Pipe_UpperVert", 0.019, 0.66, (0.84, -0.28, 2.26), mats["chrome"], col, verts=20, bevel=0.001)
    add_cyl("Pipe_CrownRun", 0.019, 0.86, (0.42, -0.28, 2.60), mats["chrome"], col, verts=20, rot=(0.0, math.radians(90.0), 0.0), bevel=0.001)
    add_cyl("Pipe_SupplyDown", 0.019, 0.42, (0.84, -0.28, 1.54), mats["chrome"], col, verts=20, bevel=0.001)
    add_hose_curve(
        "Hydraulic_Hose_Supply",
        [(px + 0.12, py - 0.10, 0.68), (1.38, 0.20, 1.05), (1.06, -0.18, 1.38), (0.84, -0.28, 1.46)],
        0.018,
        mats["hose"],
        col,
    )
    add_hose_curve(
        "Hydraulic_Hose_Return",
        [(px + 0.16, py + 0.06, 0.57), (1.42, 0.30, 0.92), (1.04, -0.10, 1.52), (0.84, -0.22, 1.72)],
        0.015,
        mats["hose"],
        col,
    )

    # Hydraulic isolation ball valve (rotates 90 deg closed on Beat 4!)
    add_box("BallValve_Body", (0.085, 0.085, 0.075), (0.84, -0.28, 1.54), mats["brass"], col, bevel=0.004)
    valve_pivot = bpy.data.objects.new("BallValve_HandlePivot", None)
    valve_pivot.location = (0.84, -0.325, 1.54)
    link_to(valve_pivot, col)
    add_box("BallValve_Lever", (0.16, 0.024, 0.018), (0.068, -0.01, 0.0), mats["iso_red"], col, bevel=0.003, parent=valve_pivot)
    objs["valve_pivot"] = valve_pivot

    # Analog pressure gauge facing front-right
    add_cyl("Gauge_Bezel", 0.075, 0.036, (0.84, -0.39, 1.82), mats["chrome"], col, verts=32, rot=(math.radians(90.0), 0.0, 0.0), bevel=0.004)
    add_cyl("Gauge_Dial", 0.065, 0.040, (0.84, -0.394, 1.82), mats["white_tag"], col, verts=32, rot=(math.radians(90.0), 0.0, 0.0), bevel=0.001)
    add_box("Gauge_GreenZero", (0.010, 0.008, 0.024), (0.806, -0.415, 1.792), mats["iso_green"], col, bevel=0.0, rot=(0.0, math.radians(40.0), 0.0))
    add_box("Gauge_RedHigh", (0.010, 0.008, 0.024), (0.874, -0.415, 1.792), mats["iso_red"], col, bevel=0.0, rot=(0.0, math.radians(-40.0), 0.0))
    needle_pivot = bpy.data.objects.new("Gauge_NeedlePivot", None)
    needle_pivot.location = (0.84, -0.420, 1.82)
    link_to(needle_pivot, col)
    add_box("Gauge_Needle", (0.007, 0.006, 0.052), (0.0, 0.0, 0.020), mats["iso_red"], col, bevel=0.001, parent=needle_pivot)
    objs["gauge_needle"] = needle_pivot

    return objs


def build_safety_systems(mats: dict[str, bpy.types.Material], col: bpy.types.Collection) -> dict[str, object]:
    objs: dict[str, object] = {}

    # 1. Yellow safety light-curtain stanchions + 6 optical beams
    beams_rig = bpy.data.objects.new("LightCurtain_Beams_Rig", None)
    link_to(beams_rig, col)
    for side, sx in (("Left", -0.66), ("Right", 0.66)):
        add_cyl(f"LC_Base_{side}", 0.078, 0.032, (sx, -0.70, 0.016), mats["frame_dark"], col, verts=24, bevel=0.003)
        add_box(f"LC_Post_{side}", (0.062, 0.062, 1.62), (sx, -0.70, 0.83), mats["iso_yellow"], col, bevel=0.006)
        add_box(f"LC_Lens_{side}", (0.022, 0.026, 0.78), (sx * 0.945, -0.70, 1.24), mats["rubber"], col, bevel=0.002)
        add_cyl(f"LC_Cap_{side}", 0.026, 0.034, (sx, -0.70, 1.66), mats["glow_amber"], col, verts=18, bevel=0.003)
    for idx in range(6):
        add_cyl(
            f"LC_Beam_{idx}",
            0.0035,
            1.24,
            (0.0, -0.70, 0.96 + idx * 0.11),
            mats["beam_red"],
            col,
            verts=10,
            rot=(0.0, math.radians(90.0), 0.0),
            bevel=0.0,
            parent=beams_rig,
        )
    objs["beams_rig"] = beams_rig

    # 2. Translucent red pinch-point danger overlay inside die space
    pinch_rig = bpy.data.objects.new("PinchPoint_Overlay_Rig", None)
    pinch_rig.location = (-0.04, 0.0, 1.26)
    link_to(pinch_rig, col)
    add_box("Pinch_Volume", (0.76, 0.46, 0.30), (0.0, 0.0, 0.0), mats["pinch_overlay"], col, bevel=0.004, parent=pinch_rig)
    for sx in (-0.38, 0.38):
        for sy in (-0.23, 0.23):
            add_box(f"PinchRailV_{sx:.2f}_{sy:.2f}", (0.012, 0.012, 0.31), (sx, sy, 0.0), mats["pinch_wire"], col, bevel=0.001, parent=pinch_rig)
    for sz in (-0.15, 0.15):
        for sy in (-0.23, 0.23):
            add_box(f"PinchRailH_{sz:.2f}_{sy:.2f}", (0.77, 0.012, 0.012), (0.0, sy, sz), mats["pinch_wire"], col, bevel=0.001, parent=pinch_rig)
    objs["pinch_rig"] = pinch_rig

    # 3. Operator Two-Hand Control Pedestal with E-Stop (console top ~1.00 m ergonomic!)
    px, py = -0.98, -1.04
    add_box("Ped_Base", (0.38, 0.34, 0.04), (px, py, 0.02), mats["frame_dark"], col, bevel=0.005)
    add_box("Ped_Shaft", (0.11, 0.11, 0.84), (px, py, 0.44), mats["frame_dark"], col, bevel=0.008)
    add_box("Ped_Console", (0.48, 0.28, 0.15), (px, py - 0.01, 0.90), mats["panel_light"], col, bevel=0.010, rot=(math.radians(24.0), 0.0, 0.0))
    add_box("Ped_HMI", (0.22, 0.12, 0.014), (px, py - 0.04, 0.975), mats["hmi"], col, bevel=0.002, rot=(math.radians(24.0), 0.0, 0.0))
    for bx in (-0.17, 0.17):
        add_cyl(f"Ped_BtnRing_{bx:.2f}", 0.030, 0.024, (px + bx, py - 0.04, 0.962), mats["rubber"], col, verts=22, rot=(math.radians(24.0), 0.0, 0.0), bevel=0.002)
        add_cyl(f"Ped_GreenBtn_{bx:.2f}", 0.022, 0.032, (px + bx, py - 0.045, 0.976), mats["iso_green"], col, verts=22, rot=(math.radians(24.0), 0.0, 0.0), bevel=0.003)
    add_cyl("EStop_Collar", 0.048, 0.020, (px, py - 0.12, 0.922), mats["iso_yellow"], col, verts=28, rot=(math.radians(24.0), 0.0, 0.0), bevel=0.003)
    add_cyl("EStop_Cap", 0.038, 0.028, (px, py - 0.135, 0.958), mats["iso_red"], col, verts=28, rot=(math.radians(24.0), 0.0, 0.0), bevel=0.007)

    # Stack light tower on rear-left crown
    add_cyl("Stack_Pole", 0.015, 0.34, (-0.70, -0.34, 2.57), mats["machined_steel"], col, verts=16, bevel=0.001)
    add_cyl("Stack_Green", 0.038, 0.072, (-0.70, -0.34, 2.75), mats["glow_green"], col, verts=24, bevel=0.003)
    add_cyl("Stack_Amber", 0.038, 0.072, (-0.70, -0.34, 2.825), mats["glow_amber"], col, verts=24, bevel=0.003)
    add_cyl("Stack_Red", 0.038, 0.072, (-0.70, -0.34, 2.90), mats["glow_red"], col, verts=24, bevel=0.003)

    # 4. Electrical Disconnect Cabinet (reachable at 1.32 m height by 1.72 m worker!)
    cx, cy, cz = 1.18, -0.18, 1.24
    add_box("Cab_Stand", (0.40, 0.28, 0.76), (cx, cy, 0.38), mats["frame_dark"], col, bevel=0.008)
    add_box("Cab_Body", (0.46, 0.32, 0.96), (cx, cy, cz), mats["panel_light"], col, bevel=0.011)
    add_box("Cab_Door", (0.42, 0.026, 0.91), (cx, cy - 0.168, cz), mats["panel_light"], col, bevel=0.006)
    add_box("Cab_Gasket", (0.435, 0.014, 0.925), (cx, cy - 0.158, cz), mats["rubber"], col, bevel=0.001)
    # ISO warning triangle with black border + exclamation
    add_cyl("Cab_WarnBorder", 0.076, 0.010, (cx, cy - 0.184, cz + 0.26), mats["rubber"], col, verts=3, rot=(math.radians(90.0), 0.0, 0.0), bevel=0.001)
    add_cyl("Cab_WarnTri", 0.062, 0.012, (cx, cy - 0.186, cz + 0.26), mats["iso_yellow"], col, verts=3, rot=(math.radians(90.0), 0.0, 0.0), bevel=0.001)
    add_box("Cab_WarnBar", (0.013, 0.015, 0.036), (cx, cy - 0.190, cz + 0.270), mats["rubber"], col, bevel=0.001)
    add_cyl("Cab_WarnDot", 0.009, 0.015, (cx, cy - 0.190, cz + 0.238), mats["rubber"], col, verts=12, rot=(math.radians(90.0), 0.0, 0.0), bevel=0.001)

    # Rotary disconnect switch (vertical ON -> horizontal OFF during Beat 3!)
    sx, sy, sz = cx - 0.04, cy - 0.188, cz + 0.03
    add_box("Disc_Plate", (0.14, 0.016, 0.14), (sx, sy, sz), mats["iso_yellow"], col, bevel=0.004)
    handle_pivot = bpy.data.objects.new("Disc_HandlePivot", None)
    handle_pivot.location = (sx, sy - 0.018, sz)
    link_to(handle_pivot, col)
    add_cyl("Disc_Knob", 0.036, 0.028, (0.0, 0.0, 0.0), mats["iso_red"], col, verts=24, rot=(math.radians(90.0), 0.0, 0.0), bevel=0.003, parent=handle_pivot)
    add_box("Disc_Bar", (0.12, 0.026, 0.028), (0.045, -0.016, 0.0), mats["iso_red"], col, bevel=0.004, parent=handle_pivot)
    objs["disc_handle"] = handle_pivot

    # LOTO hasp + red padlock + DANGER tag (visible from Beat 3 onward!)
    loto_rig = bpy.data.objects.new("LOTO_Device_Rig", None)
    loto_rig.location = (sx, sy - 0.042, sz - 0.045)
    link_to(loto_rig, col)
    add_torus("LOTO_Hasp", 0.034, 0.0065, (0.0, 0.0, 0.0), mats["chrome"], col, rot=(0.0, math.radians(90.0), 0.0), parent=loto_rig)
    add_box("LOTO_Jaw", (0.030, 0.012, 0.072), (0.0, -0.005, -0.042), mats["iso_red"], col, bevel=0.002, parent=loto_rig)
    add_torus("LOTO_Shackle", 0.024, 0.0055, (0.0, -0.014, -0.082), mats["chrome"], col, rot=(math.radians(90.0), 0.0, 0.0), parent=loto_rig)
    add_box("LOTO_PadBody", (0.058, 0.028, 0.066), (0.0, -0.014, -0.124), mats["iso_red"], col, bevel=0.006, parent=loto_rig)
    add_box("LOTO_PadBand", (0.060, 0.030, 0.012), (0.0, -0.014, -0.108), mats["white_tag"], col, bevel=0.001, parent=loto_rig)
    # Tag + cable tie cleanly connected to red jaw
    tag = bpy.data.objects.new("LOTO_Tag", None)
    tag.location = (0.075, -0.006, -0.148)
    tag.rotation_euler = (math.radians(-4.0), math.radians(7.0), math.radians(-8.0))
    link_to(tag, col)
    tag.parent = loto_rig
    add_box("Tag_Card", (0.086, 0.007, 0.155), (0.0, 0.0, 0.0), mats["white_tag"], col, bevel=0.002, parent=tag)
    add_box("Tag_RedTop", (0.076, 0.010, 0.042), (0.0, -0.002, 0.045), mats["iso_red"], col, bevel=0.001, parent=tag)
    add_box("Tag_Line0", (0.074, 0.009, 0.013), (0.0, -0.002, 0.010), mats["rubber"], col, bevel=0.001, parent=tag)
    add_box("Tag_Line1", (0.058, 0.009, 0.009), (0.0, -0.002, -0.020), mats["rubber"], col, bevel=0.001, parent=tag)
    add_box("Tag_Line2", (0.048, 0.009, 0.009), (0.0, -0.002, -0.044), mats["rubber"], col, bevel=0.001, parent=tag)
    add_cyl("Tag_Tie", 0.0028, 0.098, (-0.036, -0.001, 0.098), mats["iso_yellow"], col, verts=10, rot=(0.0, math.radians(-42.0), 0.0), bevel=0.0, parent=tag)
    objs["loto_rig"] = loto_rig

    # 5. Yellow Mechanical Die Safety Prop Block
    # Exact die daylight: Lower bolster top = 0.90 m, Upper ram platen bottom = 1.60 m (die block sits clear at x=+0.38!)
    # Block height = 0.58 m -> bottom Z = 0.90 m, top Z = 1.48 m (under upper die bottom Z = 1.48 m!)
    block_rig = bpy.data.objects.new("Safety_PropBlock_Rig", None)
    block_rig.location = (0.98, -0.92, 0.29)  # Parked beside press
    link_to(block_rig, col)
    add_box("Block_Body", (0.11, 0.11, 0.54), (0.0, 0.0, 0.0), mats["iso_yellow"], col, bevel=0.008, parent=block_rig)
    add_box("Block_TopCap", (0.135, 0.135, 0.022), (0.0, 0.0, 0.279), mats["rubber"], col, bevel=0.003, parent=block_rig)
    add_box("Block_BotCap", (0.135, 0.135, 0.022), (0.0, 0.0, -0.279), mats["rubber"], col, bevel=0.003, parent=block_rig)
    add_box("Block_Handle", (0.018, 0.056, 0.11), (0.08, 0.0, 0.0), mats["iso_red"], col, bevel=0.003, parent=block_rig)
    objs["prop_block"] = block_rig

    # 6. Clean ISO 3864 warning triangle floating beside crown front-left
    add_cyl("Callout_WarnBorder", 0.145, 0.020, (-0.42, -0.58, 1.88), mats["rubber"], col, verts=3, rot=(math.radians(90.0), 0.0, 0.0), bevel=0.004)
    add_cyl("Callout_WarnTri", 0.122, 0.024, (-0.42, -0.582, 1.88), mats["iso_yellow"], col, verts=3, rot=(math.radians(90.0), 0.0, 0.0), bevel=0.004)
    add_box("Callout_WarnBar", (0.025, 0.030, 0.082), (-0.42, -0.590, 1.898), mats["rubber"], col, bevel=0.002)
    add_cyl("Callout_WarnDot", 0.016, 0.030, (-0.42, -0.590, 1.825), mats["rubber"], col, verts=16, rot=(math.radians(90.0), 0.0, 0.0), bevel=0.001)

    return objs


def build_articulated_worker(mats: dict[str, bpy.types.Material], col: bpy.types.Collection) -> dict[str, bpy.types.Object]:
    """Build a crisp semi-realistic 1.72 m tall articulated industrial worker (boots on Z=0.0)."""
    rigs: dict[str, bpy.types.Object] = {}
    root = bpy.data.objects.new("Worker_Root", None)
    root.location = (-0.52, -1.96, 0.0)
    link_to(root, col)
    rigs["root"] = root

    # Pelvis / hip anchor at Z = 0.88 m
    pelvis = bpy.data.objects.new("Worker_Pelvis", None)
    pelvis.location = (0.0, 0.0, 0.88)
    pelvis.parent = root
    link_to(pelvis, col)
    add_box("Worker_HipBlock", (0.31, 0.21, 0.13), (0.0, 0.0, 0.0), mats["pants_dark"], col, bevel=0.032, parent=pelvis)
    rigs["pelvis"] = pelvis

    # Legs (hip -> thigh -> knee -> shin -> safety boot resting at Z = 0.0!)
    for side, sx in (("L", -0.095), ("R", 0.095)):
        hip = bpy.data.objects.new(f"Worker_Hip_{side}", None)
        hip.location = (sx, 0.0, -0.04)
        hip.parent = pelvis
        link_to(hip, col)
        add_cyl(f"Worker_Thigh_{side}", 0.068, 0.39, (0.0, 0.0, -0.205), mats["pants_dark"], col, verts=20, bevel=0.014, parent=hip)
        knee = bpy.data.objects.new(f"Worker_Knee_{side}", None)
        knee.location = (0.0, 0.0, -0.41)
        knee.parent = hip
        link_to(knee, col)
        add_sphere(f"Worker_KneeJoint_{side}", 0.062, (0.0, 0.0, 0.0), mats["pants_dark"], col, parent=knee)
        add_cyl(f"Worker_Shin_{side}", 0.056, 0.36, (0.0, 0.0, -0.19), mats["pants_dark"], col, verts=20, bevel=0.012, parent=knee)
        # Safety boot (bottom sits cleanly at local Z = -0.43 -> world Z = 0.00!)
        add_box(f"Worker_Boot_{side}", (0.105, 0.23, 0.095), (0.0, 0.048, -0.382), mats["rubber"], col, bevel=0.018, parent=knee)
        rigs[f"hip_{side}"] = hip
        rigs[f"knee_{side}"] = knee

    # Torso + hi-vis safety vest + reflective strips (0.94 .. 1.42 m)
    torso = bpy.data.objects.new("Worker_Torso", None)
    torso.location = (0.0, 0.0, 0.08)
    torso.parent = pelvis
    link_to(torso, col)
    add_box("Worker_ChestShirt", (0.37, 0.22, 0.44), (0.0, 0.0, 0.22), mats["shirt_navy"], col, bevel=0.045, parent=torso)
    add_box("Worker_HiVisVest", (0.388, 0.236, 0.39), (0.0, 0.0, 0.21), mats["hivis_vest"], col, bevel=0.036, parent=torso)
    # Reflective silver bands (horizontal + vertical shoulder stripes)
    add_box("Worker_RefBand_Low", (0.396, 0.244, 0.038), (0.0, 0.0, 0.09), mats["reflective"], col, bevel=0.004, parent=torso)
    add_box("Worker_RefBand_Mid", (0.396, 0.244, 0.038), (0.0, 0.0, 0.20), mats["reflective"], col, bevel=0.004, parent=torso)
    for sx in (-0.115, 0.115):
        add_box(f"Worker_RefStrap_{sx:.2f}", (0.036, 0.248, 0.37), (sx, 0.0, 0.225), mats["reflective"], col, bevel=0.003, parent=torso)
    rigs["torso"] = torso

    # Neck, head, safety glasses visor, and yellow hard hat (top exactly Z = 1.72 m!)
    head = bpy.data.objects.new("Worker_Head", None)
    head.location = (0.0, 0.0, 0.46)
    head.parent = torso
    link_to(head, col)
    add_cyl("Worker_Neck", 0.056, 0.10, (0.0, 0.0, 0.03), mats["skin"], col, verts=20, bevel=0.008, parent=head)
    add_sphere("Worker_Skull", 0.108, (0.0, 0.01, 0.155), mats["skin"], col, scale=(0.92, 1.0, 1.12), parent=head)
    # Safety glasses / visor across eyes (+Y is worker forward facing the press!)
    add_box("Worker_Visor", (0.165, 0.065, 0.048), (0.0, 0.088, 0.168), mats["visor_glass"], col, bevel=0.010, parent=head)
    add_box("Worker_VisorFrame", (0.172, 0.020, 0.014), (0.0, 0.095, 0.193), mats["rubber"], col, bevel=0.002, parent=head)
    # Yellow industrial hard hat + front brim (top ~1.42 + 0.30 = 1.72 m!)
    add_sphere("Worker_HardHatDome", 0.126, (0.0, 0.005, 0.220), mats["helmet_yellow"], col, scale=(0.96, 1.08, 0.68), parent=head)
    add_box("Worker_HardHatRidge", (0.042, 0.18, 0.024), (0.0, 0.005, 0.296), mats["helmet_yellow"], col, bevel=0.008, parent=head)
    add_cyl("Worker_HardHatBrim", 0.138, 0.016, (0.0, 0.035, 0.214), mats["helmet_yellow"], col, verts=28, bevel=0.004, parent=head)
    rigs["head"] = head

    # Articulated arms (Shoulder Z ~ 1.38 m)
    for side, sx in (("L", -0.235), ("R", 0.235)):
        sh = bpy.data.objects.new(f"Worker_Shoulder_{side}", None)
        sh.location = (sx, 0.0, 0.39)
        sh.parent = torso
        link_to(sh, col)
        add_sphere(f"Worker_ShoulderCap_{side}", 0.062, (0.0, 0.0, 0.0), mats["shirt_navy"], col, parent=sh)
        add_cyl(f"Worker_UpperArm_{side}", 0.050, 0.27, (0.0, 0.0, -0.14), mats["shirt_navy"], col, verts=18, bevel=0.010, parent=sh)
        el = bpy.data.objects.new(f"Worker_Elbow_{side}", None)
        el.location = (0.0, 0.0, -0.28)
        el.parent = sh
        link_to(el, col)
        add_sphere(f"Worker_ElbowJoint_{side}", 0.045, (0.0, 0.0, 0.0), mats["skin"], col, parent=el)
        add_cyl(f"Worker_Forearm_{side}", 0.042, 0.25, (0.0, 0.0, -0.13), mats["skin"], col, verts=18, bevel=0.008, parent=el)
        add_box(f"Worker_Glove_{side}", (0.068, 0.088, 0.105), (0.0, 0.012, -0.29), mats["gloves"], col, bevel=0.018, parent=el)
        rigs[f"shoulder_{side}"] = sh
        rigs[f"elbow_{side}"] = el

    return rigs


def kf(obj: bpy.types.Object, path: str, val, frame: int, idx: int = -1) -> None:
    if path == "location":
        if idx >= 0:
            obj.location[idx] = val
            obj.keyframe_insert(data_path=path, index=idx, frame=frame)
        else:
            obj.location = val
            obj.keyframe_insert(data_path=path, frame=frame)
    elif path == "rotation_euler":
        if idx >= 0:
            obj.rotation_euler[idx] = val
            obj.keyframe_insert(data_path=path, index=idx, frame=frame)
        else:
            obj.rotation_euler = val
            obj.keyframe_insert(data_path=path, frame=frame)


def animate_loto_story(
    press_objs: dict[str, object],
    safety_objs: dict[str, object],
    worker: dict[str, bpy.types.Object],
) -> None:
    """5-Beat LOTO Safety Story across 336 frames (14.0 s @ 24 fps)."""
    ram = press_objs["ram_rig"]
    valve = press_objs["valve_pivot"]
    needle = press_objs["gauge_needle"]
    disc = safety_objs["disc_handle"]
    loto = safety_objs["loto_rig"]
    pinch = safety_objs["pinch_rig"]
    beams = safety_objs["beams_rig"]
    block = safety_objs["prop_block"]

    w_root = worker["root"]
    sh_l, sh_r = worker["shoulder_L"], worker["shoulder_R"]
    el_l, el_r = worker["elbow_L"], worker["elbow_R"]
    hp_l, hp_r = worker["hip_L"], worker["hip_R"]
    kn_l, kn_r = worker["knee_L"], worker["knee_R"]

    def reset_limbs(f: int) -> None:
        kf(sh_l, "rotation_euler", (0.0, 0.0, 0.0), f)
        kf(sh_r, "rotation_euler", (0.0, 0.0, 0.0), f)
        kf(el_l, "rotation_euler", (math.radians(10), 0.0, 0.0), f)
        kf(el_r, "rotation_euler", (math.radians(10), 0.0, 0.0), f)
        kf(hp_l, "rotation_euler", (0.0, 0.0, 0.0), f)
        kf(hp_r, "rotation_euler", (0.0, 0.0, 0.0), f)
        kf(kn_l, "rotation_euler", (0.0, 0.0, 0.0), f)
        kf(kn_r, "rotation_euler", (0.0, 0.0, 0.0), f)

    def stride_pose(f: int, sign: int) -> None:
        s = math.radians(22 * sign)
        kf(hp_l, "rotation_euler", (s, 0.0, 0.0), f)
        kf(hp_r, "rotation_euler", (-s, 0.0, 0.0), f)
        # Human knee bends backward (-Y), which is negative X rotation on a downward (-Z) limb
        kf(kn_l, "rotation_euler", (-max(0.0, s * 0.85), 0.0, 0.0), f)
        kf(kn_r, "rotation_euler", (-max(0.0, -s * 0.85), 0.0, 0.0), f)
        kf(sh_l, "rotation_euler", (-s * 0.65, 0.0, 0.0), f)
        kf(sh_r, "rotation_euler", (s * 0.65, 0.0, 0.0), f)
        kf(el_l, "rotation_euler", (math.radians(22), 0.0, 0.0), f)
        kf(el_r, "rotation_euler", (math.radians(22), 0.0, 0.0), f)

    # Press cycle (press runs Beat 1, stops Beat 2, stays parked safe Beats 3–5)
    kf(ram, "location", 1.68, 1, idx=2)
    kf(ram, "location", 1.48, 32, idx=2)
    kf(ram, "location", 1.68, 60, idx=2)
    kf(ram, "location", 1.68, 336, idx=2)

    # Initial energy states
    kf(disc, "rotation_euler", (0.0, math.radians(-90), 0.0), 1)   # Vertical = ON
    kf(disc, "rotation_euler", (0.0, math.radians(-90), 0.0), 160)
    kf(disc, "rotation_euler", (0.0, 0.0, 0.0), 178)                # Horizontal = OFF!
    kf(disc, "rotation_euler", (0.0, 0.0, 0.0), 336)

    kf(valve, "rotation_euler", (0.0, 0.0, 0.0), 1)                 # Open
    kf(valve, "rotation_euler", (0.0, 0.0, 0.0), 218)
    kf(valve, "rotation_euler", (0.0, 0.0, math.radians(90)), 238)  # Closed
    kf(valve, "rotation_euler", (0.0, 0.0, math.radians(90)), 336)

    kf(needle, "rotation_euler", (0.0, math.radians(65), 0.0), 1)   # Pressurized ~140 bar
    kf(needle, "rotation_euler", (0.0, math.radians(65), 0.0), 224)
    kf(needle, "rotation_euler", (0.0, math.radians(-125), 0.0), 258)  # ZERO bar!
    kf(needle, "rotation_euler", (0.0, math.radians(-125), 0.0), 336)

    # Visibility toggles
    set_hierarchy_visibility(loto, True, frame=1)
    set_hierarchy_visibility(loto, True, frame=184)
    set_hierarchy_visibility(loto, False, frame=185)  # Red padlock + tag snapped on!

    set_hierarchy_visibility(pinch, False, frame=1)
    set_hierarchy_visibility(pinch, False, frame=269)
    set_hierarchy_visibility(pinch, True, frame=270)  # Zero-energy verified -> danger gone!

    set_hierarchy_visibility(beams, False, frame=1)
    set_hierarchy_visibility(beams, False, frame=269)
    set_hierarchy_visibility(beams, True, frame=270)

    # Yellow mechanical die safety prop block moves cleanly into die opening (x=0.38, y=-0.10, z=1.19 -> bottom 0.90, top 1.48!)
    kf(block, "location", (0.98, -0.92, 0.29), 1)
    kf(block, "location", (0.98, -0.92, 0.29), 240)
    kf(block, "location", (0.38, -0.10, 1.19), 266)
    kf(block, "location", (0.38, -0.10, 1.19), 336)

    # --- BEAT 1 (f 1..60): Worker walks toward press & observes pinch hazard ---
    kf(w_root, "location", (-0.52, -1.96, 0.0), 1)
    kf(w_root, "rotation_euler", (0.0, 0.0, math.radians(-14)), 1)
    stride_pose(1, 1)
    stride_pose(16, -1)
    stride_pose(32, 1)
    stride_pose(48, -1)
    kf(w_root, "location", (-0.18, -1.34, 0.0), 58)
    kf(w_root, "rotation_euler", (0.0, 0.0, math.radians(-6)), 58)
    reset_limbs(60)

    # --- BEAT 2 (f 61..126): Walk to control pedestal & hit Stop ---
    kf(w_root, "location", (-0.98, -1.56, 0.0), 82)
    kf(w_root, "rotation_euler", (0.0, 0.0, math.radians(4)), 82)
    stride_pose(70, 1)
    reset_limbs(84)
    # Right arm reaches forward-down to pedestal stop/E-stop (+X tilts arm forward toward +Y!)
    kf(sh_r, "rotation_euler", (math.radians(62), 0.0, math.radians(-6)), 96)
    kf(el_r, "rotation_euler", (math.radians(24), 0.0, 0.0), 96)
    kf(sh_l, "rotation_euler", (math.radians(18), 0.0, math.radians(6)), 96)
    kf(sh_r, "rotation_euler", (math.radians(62), 0.0, math.radians(-6)), 114)
    reset_limbs(126)

    # --- BEAT 3 (f 127..210): Walk to electrical disconnect cabinet, flip OFF & apply LOTO ---
    kf(w_root, "location", (0.25, -1.30, 0.0), 144)
    kf(w_root, "rotation_euler", (0.0, 0.0, math.radians(-58)), 144)
    stride_pose(138, 1)
    stride_pose(150, -1)
    kf(w_root, "location", (0.98, -0.84, 0.0), 160)
    kf(w_root, "rotation_euler", (0.0, 0.0, math.radians(-18)), 160)
    reset_limbs(162)
    # Right hand reaches UP forward to disconnect handle (Z=1.27 m) & flips OFF + snaps padlock
    kf(sh_r, "rotation_euler", (math.radians(88), 0.0, math.radians(-8)), 172)
    kf(el_r, "rotation_euler", (math.radians(22), 0.0, 0.0), 172)
    kf(sh_r, "rotation_euler", (math.radians(78), 0.0, math.radians(-10)), 194)
    kf(el_r, "rotation_euler", (math.radians(18), 0.0, 0.0), 194)
    kf(sh_l, "rotation_euler", (math.radians(52), 0.0, math.radians(14)), 194)
    kf(w_root, "location", (0.98, -0.84, 0.0), 210)

    # --- BEAT 4 (f 211..282): Step slightly right so worker touches padlock/valve while die block stays visible! ---
    reset_limbs(216)
    kf(w_root, "location", (1.28, -0.96, 0.0), 232)
    kf(w_root, "rotation_euler", (0.0, 0.0, math.radians(24)), 232)
    kf(sh_r, "rotation_euler", (math.radians(82), 0.0, math.radians(10)), 240)
    kf(el_r, "rotation_euler", (math.radians(18), 0.0, 0.0), 240)
    kf(sh_r, "rotation_euler", (math.radians(74), 0.0, math.radians(14)), 272)
    kf(w_root, "location", (1.28, -0.96, 0.0), 278)
    kf(w_root, "rotation_euler", (0.0, 0.0, math.radians(24)), 278)

    # --- BEAT 5 (f 283..336): Return to pedestal & perform Try-Out check ---
    reset_limbs(292)
    stride_pose(296, 1)
    stride_pose(306, -1)
    kf(w_root, "location", (-0.98, -1.56, 0.0), 314)
    kf(w_root, "rotation_euler", (0.0, 0.0, math.radians(4)), 314)
    kf(sh_r, "rotation_euler", (math.radians(58), 0.0, math.radians(-6)), 324)
    kf(el_r, "rotation_euler", (math.radians(22), 0.0, 0.0), 324)
    kf(sh_r, "rotation_euler", (math.radians(58), 0.0, math.radians(-6)), 336)


def setup_lighting_and_world() -> None:
    world = bpy.data.worlds.new("IndustrialCyclesWorld")
    bpy.context.scene.world = world
    world.use_nodes = True
    nt = world.node_tree
    bg = nt.nodes.get("Background")
    if bg:
        tc = nt.nodes.new("ShaderNodeTexCoord")
        sep = nt.nodes.new("ShaderNodeSeparateXYZ")
        rmp = nt.nodes.new("ShaderNodeValToRGB")
        rmp.color_ramp.elements[0].position = 0.0
        rmp.color_ramp.elements[0].color = (0.025, 0.032, 0.044, 1.0)
        rmp.color_ramp.elements[1].position = 0.65
        rmp.color_ramp.elements[1].color = (0.068, 0.088, 0.118, 1.0)
        nt.links.new(tc.outputs["Generated"], sep.inputs["Vector"])
        nt.links.new(sep.outputs["Z"], rmp.inputs["Fac"])
        nt.links.new(rmp.outputs["Color"], bg.inputs["Color"])
        bg.inputs["Strength"].default_value = 0.85

    lcol = get_or_create_collection("Lighting")

    def add_area(name: str, loc: tuple[float, float, float], target: tuple[float, float, float], energy: float, color: tuple[float, float, float], size: float) -> None:
        ld = bpy.data.lights.new(name, type="AREA")
        ld.energy = energy
        ld.color = color
        ld.shape = "RECTANGLE"
        ld.size = size
        ld.size_y = size * 0.65
        lo = bpy.data.objects.new(name, ld)
        lo.location = loc
        lo.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
        link_to(lo, lcol)

    add_area("KeyLight_Industrial", (3.8, -4.0, 4.2), (0.0, -0.2, 1.25), 540.0, (1.0, 0.96, 0.90), 3.0)
    add_area("FillLight_Cool", (-4.2, -3.2, 2.8), (0.0, -0.2, 1.25), 220.0, (0.70, 0.84, 1.0), 3.4)
    add_area("RimLight_BackTeal", (-1.2, 3.8, 4.6), (0.2, 0.0, 1.50), 680.0, (0.48, 0.84, 1.0), 3.8)
    add_area("BayLight_Top", (0.2, -0.8, 5.2), (0.0, -0.3, 1.0), 260.0, (0.94, 0.97, 1.0), 2.4)


def make_camera(name: str, loc: tuple[float, float, float], target: tuple[float, float, float], lens: float) -> bpy.types.Object:
    ccol = get_or_create_collection("Cameras")
    cd = bpy.data.cameras.new(name)
    cd.lens = lens
    co = bpy.data.objects.new(name, cd)
    co.location = loc
    co.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    link_to(co, ccol)
    return co


def configure_cycles_optix(width: int = 1280, height: int = 720, samples: int = 64) -> None:
    scene = bpy.context.scene
    scene.render.engine = "CYCLES"
    scene.cycles.device = "GPU"
    scene.cycles.samples = samples
    scene.cycles.use_adaptive_sampling = True
    scene.cycles.adaptive_threshold = 0.025
    scene.cycles.use_denoising = True
    scene.cycles.denoiser = "OPENIMAGEDENOISE"
    scene.cycles.max_bounces = 6
    scene.cycles.diffuse_bounces = 3
    scene.cycles.glossy_bounces = 3
    scene.cycles.transmission_bounces = 4
    scene.cycles.transparent_max_bounces = 6

    prefs = bpy.context.preferences.addons["cycles"].preferences
    prefs.compute_device_type = "OPTIX"
    prefs.get_devices()
    optix_found = False
    for dev in prefs.devices:
        if dev.type == "OPTIX":
            dev.use = True
            optix_found = True
        else:
            dev.use = False
    if not optix_found:
        print("[WARN] No OPTIX device found; falling back to CUDA/CPU.")
        prefs.compute_device_type = "CUDA"
        prefs.get_devices()
        for dev in prefs.devices:
            dev.use = dev.type == "CUDA"

    scene.render.resolution_x = width
    scene.render.resolution_y = height
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGBA"
    scene.frame_start = 1
    scene.frame_end = 336
    scene.render.fps = 24
    scene.view_settings.view_transform = "AgX"
    try:
        scene.view_settings.look = "AgX - Medium High Contrast"
    except TypeError:
        scene.view_settings.look = "None"
    scene.view_settings.exposure = -0.25


def main() -> None:
    opts = parse_args()
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    WORKFLOW_OUT.mkdir(parents=True, exist_ok=True)

    clear_scene()
    mats = build_materials()
    env_col = get_or_create_collection("Environment")
    ref_col = get_or_create_collection("OrthoReferences")
    press_col = get_or_create_collection("HydraulicPress")
    safety_col = get_or_create_collection("SafetySystems")
    worker_col = get_or_create_collection("WorkerCharacter")

    build_floor(mats, env_col)
    if opts["ref_front"]:
        add_reference_plane(str(opts["ref_front"]), "Ref_Front_Ortho", (0.0, 0.85, 1.425), (math.radians(90), 0.0, 0.0), 2.85, ref_col)
    if opts["ref_side"]:
        add_reference_plane(str(opts["ref_side"]), "Ref_Side_Ortho", (-1.15, 0.0, 1.425), (math.radians(90), 0.0, math.radians(90)), 2.85, ref_col)

    press_objs = build_hydraulic_press(mats, press_col)
    safety_objs = build_safety_systems(mats, safety_col)
    worker = build_articulated_worker(mats, worker_col)
    animate_loto_story(press_objs, safety_objs, worker)
    setup_lighting_and_world()

    still_spp = int(opts["still_samples"])
    configure_cycles_optix(1280, 720, samples=still_spp)
    scene = bpy.context.scene

    # Cameras
    cam_hero = make_camera("Camera_Hero", (3.95, -5.35, 2.48), (0.08, -0.35, 1.30), lens=35.0)
    cam_story = make_camera("Camera_Worker_Story", (1.68, -4.15, 1.98), (-0.42, -0.95, 1.15), lens=35.0)
    cam_loto = make_camera("Camera_LOTO_Closeup", (1.45, -2.85, 1.62), (0.68, -0.22, 1.28), lens=35.0)

    if opts["benchmark_only"]:
        scene.camera = cam_hero
        scene.frame_set(16)
        t0 = time.perf_counter()
        scene.render.filepath = str(WORKFLOW_OUT / "benchmark_cycles_optix.png")
        bpy.ops.render.render(write_still=True)
        dt = time.perf_counter() - t0
        print(f"[BENCHMARK] 1280x720 Cycles OPTIX {still_spp} spp + OIDN rendered in {dt:.2f}s")
        bpy.ops.wm.save_as_mainfile(filepath=str(BLEND_OUT))
        return

    # 1. Hero render (f 16: worker walking toward press, clear 1.72 m vs 2.85 m world scale!)
    scene.camera = cam_hero
    scene.frame_set(16)
    t0 = time.perf_counter()
    scene.render.filepath = str(HERO_PNG)
    bpy.ops.render.render(write_still=True)
    print(f"[OK] Hero Cycles PNG ({still_spp} spp): {HERO_PNG} in {time.perf_counter()-t0:.2f}s")

    # 2. Worker Story mid-action frame (f 96: worker hitting pedestal Stop while pinch-zone glows!)
    scene.camera = cam_story
    scene.frame_set(96)
    t1 = time.perf_counter()
    scene.render.filepath = str(STORY_PNG)
    bpy.ops.render.render(write_still=True)
    print(f"[OK] Story Cycles PNG ({still_spp} spp): {STORY_PNG} in {time.perf_counter()-t1:.2f}s")

    # 3. LOTO Close-up verification frame (f 278: padlock, DANGER tag, OFF switch, 0-bar gauge, yellow die block!)
    scene.camera = cam_loto
    scene.frame_set(278)
    t2 = time.perf_counter()
    scene.render.filepath = str(LOTO_PNG)
    bpy.ops.render.render(write_still=True)
    print(f"[OK] LOTO Cycles PNG ({still_spp} spp): {LOTO_PNG} in {time.perf_counter()-t2:.2f}s")

    # Smooth story camera for animation sequence
    cam_anim = make_camera("Camera_Story_Anim", (3.55, -4.85, 2.38), (0.08, -0.35, 1.32), lens=35.0)
    kf(cam_anim, "location", (3.55, -4.85, 2.38), 1)
    kf(cam_anim, "location", (2.60, -4.35, 2.10), 60)
    kf(cam_anim, "location", (1.65, -4.05, 1.95), 110)
    kf(cam_anim, "location", (2.35, -2.95, 1.72), 185)
    kf(cam_anim, "location", (2.05, -2.65, 1.65), 278)
    kf(cam_anim, "location", (2.85, -4.45, 2.18), 336)
    track = cam_anim.constraints.new("TRACK_TO")
    tgt = bpy.data.objects.new("Camera_Story_Target", None)
    link_to(tgt, get_or_create_collection("Cameras"))
    kf(tgt, "location", (0.0, -0.45, 1.32), 1)
    kf(tgt, "location", (-0.42, -0.95, 1.15), 96)
    kf(tgt, "location", (0.86, -0.30, 1.30), 190)
    kf(tgt, "location", (0.68, -0.25, 1.30), 278)
    kf(tgt, "location", (-0.30, -0.85, 1.18), 336)
    track.target = tgt
    track.track_axis = "TRACK_NEGATIVE_Z"
    track.up_axis = "UP_Y"

    scene.camera = cam_hero
    bpy.ops.wm.save_as_mainfile(filepath=str(BLEND_OUT))
    print(f"[OK] Saved Cycles scene: {BLEND_OUT}")

    if opts["render_story"]:
        STORY_FRAMES_DIR.mkdir(parents=True, exist_ok=True)
        story_spp = int(opts["story_samples"])
        configure_cycles_optix(960, 540, samples=story_spp)
        scene.camera = cam_anim
        scene.render.filepath = str(STORY_FRAMES_DIR / "frame_")
        t_anim = time.perf_counter()
        bpy.ops.render.render(animation=True)
        total_anim = time.perf_counter() - t_anim
        print(f"[OK] Story animation (336 frames, 960x540, {story_spp} spp OPTIX) done in {total_anim:.2f}s ({total_anim/336:.3f}s/frame)")


if __name__ == "__main__":
    main()

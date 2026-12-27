"""v4 Industry-Standard Multi-Camera Cycles OptiX Story Builder.

Appends reusable BMesh/PBR assets from:
  - workflow/assets/industrial_kitbash.blend (press, power pack, cabinet, LOTO hardware, valves)
  - workflow/assets/worker_library.blend     (Worker_MaintenanceTech + Worker_EHSSupervisor armatures)

Modes (pass after --):
  --benchmark-only         Benchmark 1 frame at 1280x720 (default 24 spp) + 1920x1080 96 spp check
  --stills-only            Render 3x 1920x1080 @ 96 spp hero PNGs to assets/images/
  --render-story           Render 768-frame (32s @ 24fps) 4-camera 1280x720 Cycles OptiX sequence
  --story-samples N        Override Cycles samples for story frames (default 24)
  --frame-step N           Optional frame step (default 1 = full 24fps; 2 = 12fps fast preview)
  --ref-front PATH         Optional viewport-only front silhouette reference plane
  --ref-side PATH          Optional viewport-only side silhouette reference plane
"""

from __future__ import annotations

import math
import sys
import time
from pathlib import Path

import bmesh
import bpy
from mathutils import Matrix, Vector

ROOT_DIR = Path(__file__).resolve().parent.parent.parent
ASSETS_DIR = ROOT_DIR / "assets" / "images"
WORKFLOW_ASSETS = ROOT_DIR / "workflow" / "assets"
KITBASH_BLEND = WORKFLOW_ASSETS / "industrial_kitbash.blend"
WORKER_BLEND = WORKFLOW_ASSETS / "worker_library.blend"
WORKFLOW_OUT = ROOT_DIR / "workflow" / "output"
V4_FRAMES_DIR = WORKFLOW_OUT / "v4_frames"

HERO_PNG = ASSETS_DIR / "blender_press_render.png"
STORY_PNG = ASSETS_DIR / "blender_worker_story_frame.png"
LOTO_PNG = ASSETS_DIR / "blender_press_loto_frame.png"
BLEND_OUT = WORKFLOW_OUT / "hydraulic_press_loto_v4.blend"


def parse_args() -> dict[str, object]:
    opts: dict[str, object] = {
        "benchmark_only": False,
        "stills_only": False,
        "render_story": False,
        "story_samples": 24,
        "still_samples": 96,
        "frame_step": 1,
        "ref_front": None,
        "ref_side": None,
    }
    if "--" not in sys.argv:
        return opts
    extra = sys.argv[sys.argv.index("--") + 1 :]
    i = 0
    while i < len(extra):
        a = extra[i]
        if a == "--benchmark-only":
            opts["benchmark_only"] = True
        elif a == "--stills-only":
            opts["stills_only"] = True
        elif a == "--render-story":
            opts["render_story"] = True
        elif a == "--story-samples" and i + 1 < len(extra):
            opts["story_samples"] = int(extra[i + 1]); i += 1
        elif a == "--still-samples" and i + 1 < len(extra):
            opts["still_samples"] = int(extra[i + 1]); i += 1
        elif a == "--frame-step" and i + 1 < len(extra):
            opts["frame_step"] = int(extra[i + 1]); i += 1
        elif a == "--ref-front" and i + 1 < len(extra):
            opts["ref_front"] = extra[i + 1]; i += 1
        elif a == "--ref-side" and i + 1 < len(extra):
            opts["ref_side"] = extra[i + 1]; i += 1
        i += 1
    return opts


def clear_scene() -> None:
    bpy.ops.wm.read_factory_settings(use_empty=True)


def get_col(name: str) -> bpy.types.Collection:
    if name in bpy.data.collections:
        return bpy.data.collections[name]
    c = bpy.data.collections.new(name)
    bpy.context.scene.collection.children.link(c)
    return c


def link_to(obj: bpy.types.Object, col: bpy.types.Collection) -> bpy.types.Object:
    for c in list(obj.users_collection):
        c.objects.unlink(obj)
    col.objects.link(obj)
    return obj


def append_collection(blend_path: Path, col_name: str) -> bpy.types.Collection:
    with bpy.data.libraries.load(str(blend_path), link=False) as (src, dst):
        if col_name not in src.collections:
            raise RuntimeError(f"Collection '{col_name}' not found in {blend_path}")
        dst.collections = [col_name]
    col = dst.collections[0]
    bpy.context.scene.collection.children.link(col)
    return col


def get_mat(name: str) -> bpy.types.Material:
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    raise RuntimeError(f"Expected PBR material '{name}' from industrial_kitbash.blend")


def add_chamfer_box(name: str, size, loc, mat, col, bevel=0.008, rot=(0, 0, 0), parent=None) -> bpy.types.Object:
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0, matrix=Matrix.Diagonal((size[0], size[1], size[2], 1.0)))
    if bevel > 0:
        bmesh.ops.bevel(bm, geom=bm.edges[:], offset=bevel, segments=2, affect="EDGES", clamp_overlap=True)
    m = bpy.data.meshes.new(name)
    bm.to_mesh(m); bm.free()
    o = bpy.data.objects.new(name, m)
    o.location = loc; o.rotation_euler = rot
    o.data.materials.append(mat)
    for p in m.polygons:
        p.use_smooth = True
    link_to(o, col)
    if parent:
        o.parent = parent
    return o


def add_cyl(name: str, r, d, loc, mat, col, segs=28, rot=(0, 0, 0), parent=None) -> bpy.types.Object:
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=segs, radius1=r, radius2=r, depth=d)
    m = bpy.data.meshes.new(name)
    bm.to_mesh(m); bm.free()
    o = bpy.data.objects.new(name, m)
    o.location = loc; o.rotation_euler = rot
    o.data.materials.append(mat)
    for p in m.polygons:
        p.use_smooth = True
    link_to(o, col)
    if parent:
        o.parent = parent
    return o


def add_hose(name: str, pts, r, mat, col) -> bpy.types.Object:
    cd = bpy.data.curves.new(name, type="CURVE")
    cd.dimensions = "3D"; cd.bevel_depth = r; cd.bevel_resolution = 6
    sp = cd.splines.new("NURBS")
    sp.points.add(len(pts) - 1)
    for i, (x, y, z) in enumerate(pts):
        sp.points[i].co = (x, y, z, 1.0)
    sp.use_endpoint_u = True
    o = bpy.data.objects.new(name, cd)
    o.data.materials.append(mat)
    return link_to(o, col)


def set_hierarchy_vis(obj: bpy.types.Object, hide: bool, frame: int | None = None) -> None:
    for t in [obj] + list(obj.children_recursive):
        t.hide_render = hide
        if frame is not None:
            t.keyframe_insert(data_path="hide_render", frame=frame)


def kf_obj(obj, path, val, frame, idx=-1) -> None:
    if path == "location":
        if idx >= 0:
            obj.location[idx] = val; obj.keyframe_insert(data_path=path, index=idx, frame=frame)
        else:
            obj.location = val; obj.keyframe_insert(data_path=path, frame=frame)
    elif path == "rotation_euler":
        if idx >= 0:
            obj.rotation_euler[idx] = val; obj.keyframe_insert(data_path=path, index=idx, frame=frame)
        else:
            obj.rotation_euler = val; obj.keyframe_insert(data_path=path, frame=frame)


def kf_bone(arm: bpy.types.Object, bone_name: str, rot_deg: tuple[float, float, float], frame: int) -> None:
    pb = arm.pose.bones[bone_name]
    pb.rotation_mode = "XYZ"
    pb.rotation_euler = (math.radians(rot_deg[0]), math.radians(rot_deg[1]), math.radians(rot_deg[2]))
    pb.keyframe_insert(data_path="rotation_euler", frame=frame)


def pose_worker_neutral(arm: bpy.types.Object, frame: int) -> None:
    for b in ("Pelvis", "Spine", "Chest", "Neck", "Head", "UpperArm.L", "UpperArm.R", "Forearm.L", "Forearm.R", "Thigh.L", "Thigh.R", "Shin.L", "Shin.R"):
        kf_bone(arm, b, (0, 0, 0), frame)
    kf_bone(arm, "Forearm.L", (10, 0, 0), frame)
    kf_bone(arm, "Forearm.R", (10, 0, 0), frame)


def pose_worker_stride(arm: bpy.types.Object, sign: int, frame: int) -> None:
    s = 22.0 * sign
    # +X bends downward limb FORWARD (+Y); knee bends backward (-X)
    kf_bone(arm, "Thigh.L", (s, 0, 0), frame)
    kf_bone(arm, "Thigh.R", (-s, 0, 0), frame)
    kf_bone(arm, "Shin.L", (-max(0.0, s * 0.85), 0, 0), frame)
    kf_bone(arm, "Shin.R", (-max(0.0, -s * 0.85), 0, 0), frame)
    kf_bone(arm, "UpperArm.L", (-s * 0.65, 0, 0), frame)
    kf_bone(arm, "UpperArm.R", (s * 0.65, 0, 0), frame)
    kf_bone(arm, "Forearm.L", (20, 0, 0), frame)
    kf_bone(arm, "Forearm.R", (20, 0, 0), frame)


def add_ref_plane(path_str: str, name: str, loc, rot, h_m: float, col) -> None:
    p = Path(path_str)
    if not p.exists():
        print(f"[WARN] Missing ref plane: {p}"); return
    img = bpy.data.images.load(str(p))
    w = h_m * (img.size[0] / max(1, img.size[1]))
    bpy.ops.mesh.primitive_plane_add(size=1.0, location=loc, rotation=rot)
    pl = bpy.context.active_object; pl.name = name
    pl.scale = (w, h_m, 1.0); bpy.ops.object.transform_apply(scale=True)
    pl.hide_render = True
    m = bpy.data.materials.new(f"Mat_{name}"); m.use_nodes = True
    bsdf = m.node_tree.nodes.get("Principled BSDF")
    tex = m.node_tree.nodes.new("ShaderNodeTexImage"); tex.image = img
    m.node_tree.links.new(tex.outputs["Color"], bsdf.inputs["Base Color"])
    if "Alpha" in bsdf.inputs:
        bsdf.inputs["Alpha"].default_value = 0.5
    pl.data.materials.append(m); link_to(pl, col)


def setup_world_and_lighting() -> None:
    world = bpy.data.worlds.new("IndustrialBayWorld")
    bpy.context.scene.world = world
    world.use_nodes = True
    nt = world.node_tree; bg = nt.nodes.get("Background")
    if bg:
        tc = nt.nodes.new("ShaderNodeTexCoord")
        sep = nt.nodes.new("ShaderNodeSeparateXYZ")
        rmp = nt.nodes.new("ShaderNodeValToRGB")
        rmp.color_ramp.elements[0].color = (0.022, 0.028, 0.038, 1.0)
        rmp.color_ramp.elements[1].position = 0.65
        rmp.color_ramp.elements[1].color = (0.068, 0.088, 0.118, 1.0)
        nt.links.new(tc.outputs["Generated"], sep.inputs["Vector"])
        nt.links.new(sep.outputs["Z"], rmp.inputs["Fac"])
        nt.links.new(rmp.outputs["Color"], bg.inputs["Color"])
        bg.inputs["Strength"].default_value = 0.80

    lcol = get_col("Lighting")

    def area(name, loc, tgt, energy, color, size):
        ld = bpy.data.lights.new(name, type="AREA")
        ld.energy = energy; ld.color = color
        ld.shape = "RECTANGLE"; ld.size = size; ld.size_y = size * 0.62
        lo = bpy.data.objects.new(name, ld); lo.location = loc
        lo.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
        link_to(lo, lcol)

    area("Key_FrontRight", (3.9, -4.1, 4.3), (0.1, -0.2, 1.25), 560.0, (1.0, 0.96, 0.90), 3.0)
    area("Fill_CoolLeft", (-4.2, -3.2, 2.8), (0.0, -0.2, 1.20), 230.0, (0.70, 0.84, 1.0), 3.6)
    area("Rim_BackTeal", (-1.1, 3.8, 4.6), (0.2, 0.0, 1.50), 740.0, (0.48, 0.86, 1.0), 3.8)
    area("Bay_Top", (0.2, -0.7, 5.1), (0.0, -0.2, 1.0), 280.0, (0.94, 0.97, 1.0), 2.4)


def configure_cycles_optix(width: int, height: int, samples: int) -> None:
    s = bpy.context.scene
    s.render.engine = "CYCLES"
    s.cycles.device = "GPU"
    s.cycles.samples = samples
    s.cycles.use_adaptive_sampling = True
    s.cycles.adaptive_threshold = 0.025
    s.cycles.use_denoising = True
    s.cycles.denoiser = "OPENIMAGEDENOISE"
    s.cycles.max_bounces = 6
    s.cycles.diffuse_bounces = 3
    s.cycles.glossy_bounces = 3
    s.cycles.transmission_bounces = 4
    s.cycles.transparent_max_bounces = 6

    prefs = bpy.context.preferences.addons["cycles"].preferences
    prefs.compute_device_type = "OPTIX"
    prefs.get_devices()
    for d in prefs.devices:
        d.use = d.type == "OPTIX"
    if not any(d.use for d in prefs.devices):
        prefs.compute_device_type = "CUDA"
        prefs.get_devices()
        for d in prefs.devices:
            d.use = d.type == "CUDA"

    s.render.resolution_x = width
    s.render.resolution_y = height
    s.render.resolution_percentage = 100
    s.render.image_settings.file_format = "PNG"
    s.render.image_settings.color_mode = "RGBA"
    s.frame_start = 1
    s.frame_end = 768
    s.render.fps = 24
    s.view_settings.view_transform = "AgX"
    try:
        s.view_settings.look = "AgX - Medium High Contrast"
    except TypeError:
        s.view_settings.look = "None"
    s.view_settings.exposure = -0.22


def make_cam(name, loc, tgt, lens) -> bpy.types.Object:
    cc = get_col("Cameras")
    cd = bpy.data.cameras.new(name); cd.lens = lens
    co = bpy.data.objects.new(name, cd); co.location = loc
    co.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    return link_to(co, cc)


def main() -> None:
    opts = parse_args()
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    WORKFLOW_OUT.mkdir(parents=True, exist_ok=True)
    clear_scene()

    # 1. Append ALL reusable procedural PBR materials + BMesh industrial kitbash collections
    with bpy.data.libraries.load(str(KITBASH_BLEND), link=False) as (src, dst):
        dst.materials = list(src.materials)
    for cname in ("Kit_HydraulicPress_100T", "Kit_HydraulicPowerPack", "Kit_DisconnectCabinet", "Kit_ControlPedestal", "Kit_HydraulicValves", "Kit_LOTO_Devices"):
        append_collection(KITBASH_BLEND, cname)

    # Reposition appended reusable templates cleanly in scene coordinates
    ped_col = bpy.data.collections["Kit_ControlPedestal"]
    for o in ped_col.objects:
        o.location.x += -0.98
        o.location.y += -1.04

    # Position pedestal HMI + green start buttons on top of pedestal console
    dyn_col = get_col("Scene_Dynamic")
    add_chamfer_box("Ped_HMI_Screen", (0.21, 0.11, 0.014), (-0.98, -1.02, 0.982), get_mat("PBR_HMI_Screen"), dyn_col, bevel=0.002)
    for bx in (-0.16, 0.16):
        add_cyl(f"Ped_StartBtn_{bx:.2f}", 0.022, 0.028, (-0.98 + bx, -1.02, 0.985), get_mat("PBR_Safety_Green"), dyn_col, segs=22)

    # Position hydraulic gauge + ball valve neatly on right press upright (clean unobstructed white dial!)
    hyd_col = bpy.data.collections["Kit_HydraulicValves"]
    valve_pivot = bpy.data.objects.new("BallValve_HandlePivot", None)
    valve_pivot.location = (0.84, -0.328, 1.54)
    link_to(valve_pivot, dyn_col)
    add_chamfer_box("BallValve_RedLever", (0.16, 0.022, 0.018), (0.066, -0.01, 0.0), get_mat("PBR_Safety_Red_Polymer"), dyn_col, bevel=0.003, parent=valve_pivot)

    for o in hyd_col.objects:
        if o.name == "Gauge_GlassLens":
            o.hide_render = True
        if o.name.startswith("Gauge_"):
            o.location.x += 0.84; o.location.y += -0.36; o.location.z += 1.82
        elif o.name.startswith("BallValve_"):
            o.location.x += 0.60; o.location.y += -0.28; o.location.z += 1.54

    add_chamfer_box("Gauge_Manifold", (0.20, 0.19, 0.22), (0.84, -0.28, 1.82), get_mat("PBR_Brushed_Steel"), dyn_col, bevel=0.006)
    add_chamfer_box("Gauge_GreenZero", (0.010, 0.008, 0.024), (0.806, -0.412, 1.792), get_mat("PBR_Safety_Green"), dyn_col, bevel=0.0, rot=(0, math.radians(40), 0))
    add_chamfer_box("Gauge_RedHigh", (0.010, 0.008, 0.024), (0.874, -0.412, 1.792), get_mat("PBR_Safety_Red_Polymer"), dyn_col, bevel=0.0, rot=(0, math.radians(-40), 0))
    needle_pivot = bpy.data.objects.new("Gauge_NeedlePivot", None)
    needle_pivot.location = (0.84, -0.414, 1.82)
    link_to(needle_pivot, dyn_col)
    add_chamfer_box("Gauge_Needle", (0.007, 0.005, 0.050), (0, 0, 0.020), get_mat("PBR_Safety_Red_Polymer"), dyn_col, bevel=0.001, parent=needle_pivot)

    # Hydraulic pipes & braided hoses linking power pack to manifold
    add_cyl("Pipe_UpperVert", 0.019, 0.66, (0.84, -0.28, 2.26), get_mat("PBR_Machined_Chrome"), dyn_col)
    add_cyl("Pipe_CrownRun", 0.019, 0.86, (0.42, -0.28, 2.60), get_mat("PBR_Machined_Chrome"), dyn_col, rot=(0, math.radians(90), 0))
    add_cyl("Pipe_SupplyDown", 0.019, 0.42, (0.84, -0.28, 1.54), get_mat("PBR_Machined_Chrome"), dyn_col)
    add_hose("Hose_Supply", [(1.30, 0.34, 0.68), (1.38, 0.16, 1.05), (1.06, -0.18, 1.38), (0.84, -0.28, 1.46)], 0.018, get_mat("PBR_Braided_Hose"), dyn_col)
    add_hose("Hose_Return", [(1.34, 0.50, 0.57), (1.42, 0.28, 0.92), (1.04, -0.10, 1.52), (0.84, -0.22, 1.72)], 0.015, get_mat("PBR_Braided_Hose"), dyn_col)

    # Position LOTO scissor hasp + red padlock + DANGER tag onto disconnect switch
    cx, cy, cz = 1.18, -0.18, 1.24
    swx, swy, swz = cx - 0.04, cy - 0.186, cz + 0.03
    add_chamfer_box("Cab_WarnBorder", (0.135, 0.008, 0.120), (cx, cy - 0.182, cz + 0.27), get_mat("PBR_Black_Rubber"), dyn_col, bevel=0.002)
    add_cyl("Cab_WarnTri", 0.062, 0.012, (cx, cy - 0.186, cz + 0.26), get_mat("PBR_Safety_Yellow_Matte"), dyn_col, segs=3, rot=(math.radians(90), 0, 0))
    add_chamfer_box("Cab_WarnBar", (0.013, 0.014, 0.036), (cx, cy - 0.191, cz + 0.270), get_mat("PBR_Black_Rubber"), dyn_col, bevel=0.001)
    add_cyl("Cab_WarnDot", 0.009, 0.014, (cx, cy - 0.191, cz + 0.238), get_mat("PBR_Black_Rubber"), dyn_col, segs=14, rot=(math.radians(90), 0, 0))

    add_chamfer_box("Disc_SwitchPlate", (0.14, 0.016, 0.14), (swx, swy, swz), get_mat("PBR_Safety_Yellow_Matte"), dyn_col, bevel=0.004)
    disc_pivot = bpy.data.objects.new("Disc_HandlePivot", None)
    disc_pivot.location = (swx, swy - 0.018, swz)
    link_to(disc_pivot, dyn_col)
    add_cyl("Disc_Knob", 0.036, 0.028, (0, 0, 0), get_mat("PBR_Safety_Red_Polymer"), dyn_col, rot=(math.radians(90), 0, 0), parent=disc_pivot)
    add_chamfer_box("Disc_Bar", (0.12, 0.026, 0.028), (0.045, -0.016, 0), get_mat("PBR_Safety_Red_Polymer"), dyn_col, bevel=0.004, parent=disc_pivot)

    loto_col = bpy.data.collections["Kit_LOTO_Devices"]
    loto_rig = bpy.data.objects.new("LOTO_Device_Rig", None)
    loto_rig.location = (swx, swy - 0.042, swz - 0.045)
    link_to(loto_rig, dyn_col)
    for o in list(loto_col.objects):
        o.parent = loto_rig
    add_cyl("Tag_Tie", 0.0028, 0.098, (0.040, -0.004, -0.048), get_mat("PBR_Safety_Yellow_Matte"), dyn_col, segs=10, rot=(0, math.radians(-42), 0), parent=loto_rig)

    # Factory concrete floor + ISO hazard border
    env = get_col("Environment")
    bpy.ops.mesh.primitive_plane_add(size=42.0, location=(0, 0, 0))
    fl = bpy.context.active_object; fl.name = "Factory_Floor"
    fl.data.materials.append(get_mat("PBR_Factory_Concrete_Floor")); link_to(fl, env)
    sw, sh = 0.11, 0.006
    x0, x1, y0, y1 = -1.42, 1.66, -1.42, 1.06
    hcx, hcy = (x0 + x1) / 2, (y0 + y1) / 2
    add_chamfer_box("Hazard_F", (x1 - x0 + sw, sw, sh), (hcx, y0, sh / 2), get_mat("PBR_Hazard_Stripes"), env, bevel=0.0)
    add_chamfer_box("Hazard_B", (x1 - x0 + sw, sw, sh), (hcx, y1, sh / 2), get_mat("PBR_Hazard_Stripes"), env, bevel=0.0)
    add_chamfer_box("Hazard_L", (sw, y1 - y0 - sw, sh), (x0, hcy, sh / 2), get_mat("PBR_Hazard_Stripes"), env, bevel=0.0)
    add_chamfer_box("Hazard_R", (sw, y1 - y0 - sw, sh), (x1, hcy, sh / 2), get_mat("PBR_Hazard_Stripes"), env, bevel=0.0)

    # Optional orthographic silhouette reference planes
    ref_col = get_col("OrthoReferences")
    if opts["ref_front"]:
        add_ref_plane(str(opts["ref_front"]), "Ref_Front_Ortho", (0, 0.85, 1.425), (math.radians(90), 0, 0), 2.85, ref_col)
    if opts["ref_side"]:
        add_ref_plane(str(opts["ref_side"]), "Ref_Side_Ortho", (-1.15, 0, 1.425), (math.radians(90), 0, math.radians(90)), 2.85, ref_col)

    # Moving Upper Ram Platen + Die
    ram_rig = bpy.data.objects.new("Upper_Ram_Rig", None)
    ram_rig.location = (0, 0, 1.68)
    link_to(ram_rig, dyn_col)
    add_cyl("Piston_Rod", 0.088, 0.82, (0, 0, 0.44), get_mat("PBR_Machined_Chrome"), dyn_col, segs=36, parent=ram_rig)
    add_chamfer_box("Upper_Ram", (1.04, 0.74, 0.16), (0, 0, 0), get_mat("PBR_Industrial_Enamel_Blue"), dyn_col, bevel=0.011, parent=ram_rig)
    add_chamfer_box("Upper_Ram_Trim", (1.05, 0.032, 0.048), (0, -0.365, -0.042), get_mat("PBR_Safety_Yellow_Matte"), dyn_col, bevel=0.003, parent=ram_rig)
    add_chamfer_box("Upper_DieShoe", (0.62, 0.48, 0.075), (-0.06, 0, -0.117), get_mat("PBR_Cast_Dark_Steel"), dyn_col, bevel=0.005, parent=ram_rig)
    add_chamfer_box("Upper_DieBlock", (0.46, 0.34, 0.055), (-0.06, 0, -0.182), get_mat("PBR_Brushed_Steel"), dyn_col, bevel=0.004, parent=ram_rig)

    # Light curtains + beams + Fresnel pinch-point overlay
    beams_rig = bpy.data.objects.new("LightCurtain_Beams", None)
    link_to(beams_rig, dyn_col)
    for side, sx in (("L", -0.66), ("R", 0.66)):
        add_cyl(f"LC_Base_{side}", 0.078, 0.032, (sx, -0.70, 0.016), get_mat("PBR_Cast_Dark_Steel"), dyn_col)
        add_chamfer_box(f"LC_Post_{side}", (0.062, 0.062, 1.62), (sx, -0.70, 0.83), get_mat("PBR_Safety_Yellow_Matte"), dyn_col, bevel=0.006)
        add_chamfer_box(f"LC_Lens_{side}", (0.022, 0.026, 0.78), (sx * 0.945, -0.70, 1.24), get_mat("PBR_Black_Rubber"), dyn_col, bevel=0.002)
        add_cyl(f"LC_Cap_{side}", 0.026, 0.034, (sx, -0.70, 1.66), get_mat("PBR_Beacon_Amber"), dyn_col)
    for idx in range(6):
        add_cyl(f"LC_Beam_{idx}", 0.0038, 1.24, (0, -0.70, 0.96 + idx * 0.11), get_mat("PBR_Curtain_Beam"), dyn_col, segs=10, rot=(0, math.radians(90), 0), parent=beams_rig)

    pinch_rig = bpy.data.objects.new("PinchZone_Rig", None)
    pinch_rig.location = (-0.04, 0, 1.26)
    link_to(pinch_rig, dyn_col)
    add_chamfer_box("Pinch_FresnelVol", (0.76, 0.46, 0.30), (0, 0, 0), get_mat("PBR_Hazard_Pinch_Glow"), dyn_col, bevel=0.005, parent=pinch_rig)
    for sx in (-0.38, 0.38):
        for sy in (-0.23, 0.23):
            add_chamfer_box(f"PRV_{sx:.2f}_{sy:.2f}", (0.012, 0.012, 0.31), (sx, sy, 0), get_mat("PBR_Pinch_Rail"), dyn_col, bevel=0.001, parent=pinch_rig)

    # Stack light tower (red/amber/green)
    add_cyl("Stack_Pole", 0.015, 0.34, (-0.70, -0.34, 2.57), get_mat("PBR_Brushed_Steel"), dyn_col)
    add_cyl("Stack_Green", 0.038, 0.072, (-0.70, -0.34, 2.75), get_mat("PBR_Beacon_Green"), dyn_col)
    add_cyl("Stack_Amber", 0.038, 0.072, (-0.70, -0.34, 2.825), get_mat("PBR_Beacon_Amber"), dyn_col)
    add_cyl("Stack_Red", 0.038, 0.072, (-0.70, -0.34, 2.90), get_mat("PBR_Beacon_Red"), dyn_col)

    # Yellow mechanical die safety prop block (height 0.58 m: Z=0.90..1.48!)
    block_rig = bpy.data.objects.new("Safety_PropBlock_Rig", None)
    block_rig.location = (0.98, -0.92, 0.29)
    link_to(block_rig, dyn_col)
    add_chamfer_box("Block_Body", (0.11, 0.11, 0.54), (0, 0, 0), get_mat("PBR_Safety_Yellow_Matte"), dyn_col, bevel=0.008, parent=block_rig)
    add_chamfer_box("Block_Top", (0.135, 0.135, 0.022), (0, 0, 0.279), get_mat("PBR_Black_Rubber"), dyn_col, bevel=0.003, parent=block_rig)
    add_chamfer_box("Block_Bot", (0.135, 0.135, 0.022), (0, 0, -0.279), get_mat("PBR_Black_Rubber"), dyn_col, bevel=0.003, parent=block_rig)
    add_chamfer_box("Block_Handle", (0.018, 0.056, 0.11), (0.08, 0, 0), get_mat("PBR_Safety_Red_Polymer"), dyn_col, bevel=0.003, parent=block_rig)

    # ISO warning triangle sign beside press crown left
    add_cyl("Warn_Tri", 0.125, 0.022, (-0.42, -0.58, 1.88), get_mat("PBR_Safety_Yellow_Matte"), dyn_col, segs=3, rot=(math.radians(90), 0, 0))
    add_chamfer_box("Warn_Bar", (0.025, 0.028, 0.080), (-0.42, -0.59, 1.898), get_mat("PBR_Black_Rubber"), dyn_col, bevel=0.002)
    add_cyl("Warn_Dot", 0.016, 0.028, (-0.42, -0.59, 1.825), get_mat("PBR_Black_Rubber"), dyn_col, segs=16, rot=(math.radians(90), 0, 0))

    # 2. Append 2 Armature-Rigged Workers from worker_library.blend!
    append_collection(WORKER_BLEND, "Worker_MaintenanceTech")
    append_collection(WORKER_BLEND, "Worker_EHSSupervisor")
    tech = bpy.data.objects["Worker_MaintenanceTech_Rig"]
    sup = bpy.data.objects["Worker_EHSSupervisor_Rig"]

    # Supervisor stands calmly observing from back-left outside yellow perimeter
    sup.location = (-1.92, -0.78, 0.0)
    sup.rotation_euler = (0, 0, math.radians(-58))
    pose_worker_neutral(sup, 1)
    kf_bone(sup, "UpperArm.L", (34, 0, 6), 1)
    kf_bone(sup, "Forearm.L", (46, 0, 0), 1)

    # 3. Animate 32.0 s (768 frames @ 24 fps) 4-Camera LOTO Story!
    # Press cycle: strokes Beat 1, parked Beats 2–4
    kf_obj(ram_rig, "location", 1.68, 1, idx=2)
    kf_obj(ram_rig, "location", 1.44, 72, idx=2)
    kf_obj(ram_rig, "location", 1.68, 130, idx=2)
    kf_obj(ram_rig, "location", 1.68, 768, idx=2)

    # Switch ON -> horizontal OFF (Cam 3 f 420)
    kf_obj(disc_pivot, "rotation_euler", (0, math.radians(-90), 0), 1)
    kf_obj(disc_pivot, "rotation_euler", (0, math.radians(-90), 0), 408)
    kf_obj(disc_pivot, "rotation_euler", (0, 0, 0), 432)
    kf_obj(disc_pivot, "rotation_euler", (0, 0, 0), 768)

    # Valve OPEN -> CLOSED (f 504..528); Gauge pressurized -> 0 bar (f 512..560)
    kf_obj(valve_pivot, "rotation_euler", (0, 0, 0), 1)
    kf_obj(valve_pivot, "rotation_euler", (0, 0, 0), 500)
    kf_obj(valve_pivot, "rotation_euler", (0, 0, math.radians(90)), 524)
    kf_obj(valve_pivot, "rotation_euler", (0, 0, math.radians(90)), 768)

    kf_obj(needle_pivot, "rotation_euler", (0, math.radians(65), 0), 1)
    kf_obj(needle_pivot, "rotation_euler", (0, math.radians(65), 0), 508)
    kf_obj(needle_pivot, "rotation_euler", (0, math.radians(-125), 0), 558)
    kf_obj(needle_pivot, "rotation_euler", (0, math.radians(-125), 0), 768)

    # LOTO padlock appears f 456; Yellow die block seated f 540..558; Pinch zone OFF f 559 so LOTO 1080p still (f 560) shows ALL 5 proofs!
    set_hierarchy_vis(loto_rig, True, 1); set_hierarchy_vis(loto_rig, True, 455); set_hierarchy_vis(loto_rig, False, 456)
    set_hierarchy_vis(pinch_rig, False, 1); set_hierarchy_vis(pinch_rig, False, 558); set_hierarchy_vis(pinch_rig, True, 559)
    set_hierarchy_vis(beams_rig, False, 1); set_hierarchy_vis(beams_rig, False, 558); set_hierarchy_vis(beams_rig, True, 559)

    kf_obj(block_rig, "location", (0.98, -0.92, 0.29), 1)
    kf_obj(block_rig, "location", (0.98, -0.92, 0.29), 532)
    kf_obj(block_rig, "location", (0.38, -0.10, 1.19), 556)
    kf_obj(block_rig, "location", (0.38, -0.10, 1.19), 768)

    # Tech Beat 1 (f 1..192): Walks up to press
    kf_obj(tech, "location", (-0.54, -2.06, 0), 1); kf_obj(tech, "rotation_euler", (0, 0, math.radians(-14)), 1)
    for f, sg in [(1, 1), (28, -1), (56, 1), (84, -1), (112, 1)]:
        pose_worker_stride(tech, sg, f)
    kf_obj(tech, "location", (-0.22, -1.36, 0), 130); kf_obj(tech, "rotation_euler", (0, 0, math.radians(-6)), 130)
    pose_worker_neutral(tech, 140)

    # Tech Beat 2 (f 193..360): Steps to pedestal & hits Stop (pinch stays red!)
    kf_obj(tech, "location", (-0.98, -1.56, 0), 220); kf_obj(tech, "rotation_euler", (0, 0, math.radians(4)), 220)
    pose_worker_stride(tech, 1, 200); pose_worker_neutral(tech, 224)
    kf_bone(tech, "UpperArm.R", (60, 0, -6), 255); kf_bone(tech, "Forearm.R", (24, 0, 0), 255)
    kf_bone(tech, "UpperArm.R", (60, 0, -6), 315); pose_worker_neutral(tech, 345)

    # Tech Beat 3 (f 361..576): Stands cleanly to RIGHT side of disconnect cab so camera sees lock + switch + gauge + die block!
    kf_obj(tech, "location", (1.84, -0.58, 0), 395); kf_obj(tech, "rotation_euler", (0, 0, math.radians(92)), 395)
    pose_worker_stride(tech, 1, 372); pose_worker_stride(tech, -1, 384); pose_worker_neutral(tech, 400)
    kf_bone(tech, "UpperArm.L", (72, 0, 10), 425); kf_bone(tech, "Forearm.L", (16, 0, 0), 425)
    kf_bone(tech, "UpperArm.L", (72, 0, 10), 545); kf_bone(tech, "UpperArm.R", (22, 0, 0), 425)

    # Tech Beat 4 (f 577..768): Steps back to pedestal for Try-Out test
    pose_worker_neutral(tech, 595)
    kf_obj(tech, "location", (-0.98, -1.56, 0), 665); kf_obj(tech, "rotation_euler", (0, 0, math.radians(4)), 665)
    pose_worker_stride(tech, 1, 635); pose_worker_stride(tech, -1, 650); pose_worker_neutral(tech, 670)
    kf_bone(tech, "UpperArm.R", (58, 0, -6), 695); kf_bone(tech, "Forearm.R", (22, 0, 0), 695)
    kf_bone(tech, "UpperArm.R", (58, 0, -6), 768)

    # 4. World, Lighting & 4 Cameras
    setup_world_and_lighting()
    cam1 = make_cam("Cam1_Hero", (4.15, -5.65, 2.52), (-0.12, -0.35, 1.32), 34.0)
    cam2 = make_cam("Cam2_Pedestal", (1.68, -4.18, 1.98), (-0.42, -0.95, 1.15), 35.0)
    cam3 = make_cam("Cam3_LOTO_65mm", (1.55, -3.28, 1.54), (0.68, -0.22, 1.28), 35.0)
    cam4 = make_cam("Cam4_VerifySafe", (3.65, -5.15, 2.35), (0.05, -0.35, 1.28), 35.0)

    # Bind timeline camera switch markers for crisp 4-camera cut!
    scene = bpy.context.scene
    for fr, cam, lbl in [(1, cam1, "Cam1_Establishing"), (193, cam2, "Cam2_Pedestal"), (361, cam3, "Cam3_LOTO_Closeup"), (577, cam4, "Cam4_TryOut")]:
        mk = scene.timeline_markers.new(lbl, frame=fr)
        mk.camera = cam

    if opts["benchmark_only"]:
        configure_cycles_optix(1280, 720, samples=int(opts["story_samples"]))
        scene.camera = cam1; scene.frame_set(45)
        t0 = time.perf_counter()
        scene.render.filepath = str(WORKFLOW_OUT / "v4_bench_720p.png")
        bpy.ops.render.render(write_still=True)
        print(f"[BENCH 720p {opts['story_samples']}spp] {time.perf_counter()-t0:.2f}s")
        bpy.ops.wm.save_as_mainfile(filepath=str(BLEND_OUT))
        return

    # Save assembled .blend BEFORE heavy renders
    scene.camera = cam1
    bpy.ops.wm.save_as_mainfile(filepath=str(BLEND_OUT))
    print(f"[OK] Saved v4 scene: {BLEND_OUT}")

    if not opts["render_story"] or opts["stills_only"]:
        still_spp = int(opts["still_samples"])
        configure_cycles_optix(1920, 1080, samples=still_spp)
        for cam, fr, out_png, label in [
            (cam1, 42, HERO_PNG, "Hero 1080p"),
            (cam2, 270, STORY_PNG, "Story 1080p"),
            (cam3, 560, LOTO_PNG, "LOTO 1080p"),
        ]:
            scene.camera = cam; scene.frame_set(fr)
            t0 = time.perf_counter()
            scene.render.filepath = str(out_png)
            bpy.ops.render.render(write_still=True)
            print(f"[OK] {label} ({still_spp} spp OPTIX): {out_png} in {time.perf_counter()-t0:.2f}s")

    if opts["render_story"]:
        V4_FRAMES_DIR.mkdir(parents=True, exist_ok=True)
        story_spp = int(opts["story_samples"])
        fstep = max(1, int(opts["frame_step"]))
        configure_cycles_optix(1280, 720, samples=story_spp)
        scene.frame_step = fstep
        scene.render.filepath = str(V4_FRAMES_DIR / "frame_")
        # Ensure marker-based camera switching is active (no override)
        t_anim = time.perf_counter()
        bpy.ops.render.render(animation=True)
        dt = time.perf_counter() - t_anim
        n_frames = len(range(1, 769, fstep))
        print(f"[OK] v4 Story ({n_frames} frames, step={fstep}, 1280x720, {story_spp} spp OPTIX) in {dt:.2f}s ({dt/n_frames:.3f}s/fr)")


if __name__ == "__main__":
    main()

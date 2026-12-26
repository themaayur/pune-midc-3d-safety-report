"""Blender 4.5 LTS procedural builder for a semi-realistic CAD-like 100-ton hydraulic press
with pinch-point hazard zone, light curtains, operator control pedestal (E-stop), hydraulic
isolation valve + pressure gauge, LOTO electrical disconnect cabinet (hasp, padlock, DANGER tag),
and mechanical die safety prop block.

Usage (Windows PowerShell):
    & "C:\\Program Files\\Blender Foundation\\Blender 4.5\\blender.exe" --background --python workflow\\scripts\\build_press_scene_bpy.py
"""

from __future__ import annotations

import math
import os
import sys
from pathlib import Path

import bpy
from mathutils import Vector

# Output paths
ROOT_DIR = Path(__file__).resolve().parent.parent.parent
ASSETS_DIR = ROOT_DIR / "assets" / "images"
WORKFLOW_OUT = ROOT_DIR / "workflow" / "output"
HERO_PNG = ASSETS_DIR / "blender_press_render.png"
LOTO_PNG = ASSETS_DIR / "blender_press_loto_frame.png"
BLEND_OUT = WORKFLOW_OUT / "hydraulic_press_loto.blend"


def parse_extra_args() -> dict[str, bool]:
    flags = {"render_frames": False}
    if "--" in sys.argv:
        extra = sys.argv[sys.argv.index("--") + 1 :]
        if "--render-frames" in extra:
            flags["render_frames"] = True
    return flags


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


def set_bsdf_input(bsdf: bpy.types.Node, names: tuple[str, ...], value) -> None:
    for n in names:
        if n in bsdf.inputs:
            bsdf.inputs[n].default_value = value
            return


def make_material(
    name: str,
    color: tuple[float, float, float, float],
    metallic: float = 0.0,
    roughness: float = 0.45,
    specular: float = 0.5,
    coat: float = 0.0,
    emission: tuple[float, float, float, float] | None = None,
    emission_strength: float = 0.0,
    alpha: float = 1.0,
) -> bpy.types.Material:
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    mat = bpy.data.materials.new(name=name)
    mat.use_nodes = True
    nt = mat.node_tree
    bsdf = nt.nodes.get("Principled BSDF")
    set_bsdf_input(bsdf, ("Base Color",), color)
    set_bsdf_input(bsdf, ("Metallic",), metallic)
    set_bsdf_input(bsdf, ("Roughness",), roughness)
    set_bsdf_input(bsdf, ("Specular IOR Level", "Specular"), specular)
    if coat > 0.0:
        set_bsdf_input(bsdf, ("Coat Weight", "Clearcoat"), coat)
        set_bsdf_input(bsdf, ("Coat Roughness", "Clearcoat Roughness"), 0.15)
    if emission is not None and emission_strength > 0.0:
        set_bsdf_input(bsdf, ("Emission Color", "Emission"), emission)
        set_bsdf_input(bsdf, ("Emission Strength",), emission_strength)
    if alpha < 1.0:
        set_bsdf_input(bsdf, ("Alpha",), alpha)
        mat.blend_method = "BLEND" if hasattr(mat, "blend_method") else "OPAQUE"
    return mat


def make_floor_hazard_stripe_mat() -> bpy.types.Material:
    name = "Mat_Hazard_Stripes"
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    mat = bpy.data.materials.new(name=name)
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()

    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    tex_coord = nt.nodes.new("ShaderNodeTexCoord")
    mapping = nt.nodes.new("ShaderNodeMapping")
    wave = nt.nodes.new("ShaderNodeTexWave")
    ramp = nt.nodes.new("ShaderNodeValToRGB")

    mapping.inputs["Rotation"].default_value = (0.0, 0.0, math.radians(45.0))
    wave.wave_type = "BANDS"
    wave.bands_direction = "X"
    wave.inputs["Scale"].default_value = 3.2
    wave.inputs["Distortion"].default_value = 0.0

    ramp.color_ramp.interpolation = "CONSTANT"
    ramp.color_ramp.elements[0].position = 0.0
    ramp.color_ramp.elements[0].color = (0.03, 0.035, 0.04, 1.0)
    ramp.color_ramp.elements[1].position = 0.5
    ramp.color_ramp.elements[1].color = (0.94, 0.67, 0.02, 1.0)

    set_bsdf_input(bsdf, ("Roughness",), 0.42)
    set_bsdf_input(bsdf, ("Metallic",), 0.05)

    nt.links.new(tex_coord.outputs["Object"], mapping.inputs["Vector"])
    nt.links.new(mapping.outputs["Vector"], wave.inputs["Vector"])
    nt.links.new(wave.outputs["Fac"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], bsdf.inputs["Base Color"])
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return mat


def make_concrete_floor_mat() -> bpy.types.Material:
    name = "Mat_Industrial_Floor"
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    mat = bpy.data.materials.new(name=name)
    mat.use_nodes = True
    nt = mat.node_tree
    bsdf = nt.nodes.get("Principled BSDF")
    tex_coord = nt.nodes.new("ShaderNodeTexCoord")
    noise = nt.nodes.new("ShaderNodeTexNoise")
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    bump = nt.nodes.new("ShaderNodeBump")

    noise.inputs["Scale"].default_value = 18.0
    noise.inputs["Detail"].default_value = 6.0
    noise.inputs["Roughness"].default_value = 0.6

    ramp.color_ramp.elements[0].position = 0.25
    ramp.color_ramp.elements[0].color = (0.065, 0.075, 0.09, 1.0)
    ramp.color_ramp.elements[1].position = 0.8
    ramp.color_ramp.elements[1].color = (0.115, 0.13, 0.15, 1.0)

    bump.inputs["Strength"].default_value = 0.06
    set_bsdf_input(bsdf, ("Roughness",), 0.56)
    set_bsdf_input(bsdf, ("Specular IOR Level", "Specular"), 0.35)

    nt.links.new(tex_coord.outputs["Object"], noise.inputs["Vector"])
    nt.links.new(noise.outputs["Fac"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], bsdf.inputs["Base Color"])
    nt.links.new(noise.outputs["Fac"], bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    return mat


def add_bevel(obj: bpy.types.Object, width: float = 0.014, segments: int = 3) -> None:
    mod = obj.modifiers.new(name="Bevel", type="BEVEL")
    mod.width = width
    mod.segments = segments
    mod.limit_method = "ANGLE"
    mod.angle_limit = math.radians(32.0)
    bpy.context.view_layer.objects.active = obj
    bpy.ops.object.shade_smooth()
    if hasattr(obj.data, "polygons"):
        # Weighted normal keeps CAD-like flat panels crisp without shading balloons.
        wn = obj.modifiers.new(name="WeightedNormal", type="WEIGHTED_NORMAL")
        wn.keep_sharp = True


def add_box(
    name: str,
    size: tuple[float, float, float],
    loc: tuple[float, float, float],
    mat: bpy.types.Material,
    col: bpy.types.Collection,
    bevel: float = 0.014,
    rot: tuple[float, float, float] = (0.0, 0.0, 0.0),
) -> bpy.types.Object:
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=loc, rotation=rot)
    obj = bpy.context.active_object
    obj.name = name
    obj.scale = size
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    obj.data.materials.append(mat)
    if bevel > 0.0:
        add_bevel(obj, width=bevel, segments=3)
    return link_to(obj, col)


def add_cyl(
    name: str,
    radius: float,
    depth: float,
    loc: tuple[float, float, float],
    mat: bpy.types.Material,
    col: bpy.types.Collection,
    verts: int = 40,
    rot: tuple[float, float, float] = (0.0, 0.0, 0.0),
    bevel: float = 0.005,
) -> bpy.types.Object:
    bpy.ops.mesh.primitive_cylinder_add(vertices=verts, radius=radius, depth=depth, location=loc, rotation=rot)
    obj = bpy.context.active_object
    obj.name = name
    obj.data.materials.append(mat)
    if bevel > 0.0:
        add_bevel(obj, width=bevel, segments=2)
    else:
        bpy.ops.object.shade_smooth()
    return link_to(obj, col)


def add_torus(
    name: str,
    major_radius: float,
    minor_radius: float,
    loc: tuple[float, float, float],
    mat: bpy.types.Material,
    col: bpy.types.Collection,
    rot: tuple[float, float, float] = (0.0, 0.0, 0.0),
) -> bpy.types.Object:
    bpy.ops.mesh.primitive_torus_add(
        major_radius=major_radius,
        minor_radius=minor_radius,
        major_segments=32,
        minor_segments=14,
        location=loc,
        rotation=rot,
    )
    obj = bpy.context.active_object
    obj.name = name
    obj.data.materials.append(mat)
    bpy.ops.object.shade_smooth()
    return link_to(obj, col)


def build_materials() -> dict[str, bpy.types.Material]:
    return {
        "floor": make_concrete_floor_mat(),
        "backdrop": make_material("Mat_Backdrop", (0.038, 0.048, 0.064, 1.0), metallic=0.0, roughness=0.92),
        "hazard_stripes": make_floor_hazard_stripe_mat(),
        "frame_blue": make_material("Mat_Frame_SlateBlue", (0.11, 0.21, 0.30, 1.0), metallic=0.35, roughness=0.36, coat=0.25),
        "frame_dark": make_material("Mat_Frame_DarkSteel", (0.075, 0.088, 0.105, 1.0), metallic=0.55, roughness=0.40),
        "panel_light": make_material("Mat_Cabinet_LightGrey", (0.58, 0.62, 0.66, 1.0), metallic=0.18, roughness=0.34, coat=0.2),
        "machined_steel": make_material("Mat_Machined_Steel", (0.52, 0.56, 0.60, 1.0), metallic=0.92, roughness=0.26),
        "chrome": make_material("Mat_Chrome", (0.86, 0.89, 0.92, 1.0), metallic=1.0, roughness=0.08),
        "brass": make_material("Mat_Brass", (0.82, 0.62, 0.20, 1.0), metallic=0.95, roughness=0.22),
        "iso_yellow": make_material("Mat_ISO_Yellow", (0.94, 0.66, 0.02, 1.0), metallic=0.08, roughness=0.30, coat=0.3),
        "iso_red": make_material("Mat_ISO_Red", (0.82, 0.07, 0.07, 1.0), metallic=0.08, roughness=0.28, coat=0.35),
        "iso_green": make_material("Mat_ISO_Green", (0.05, 0.58, 0.22, 1.0), metallic=0.08, roughness=0.30, coat=0.25),
        "iso_blue": make_material("Mat_ISO_Blue", (0.04, 0.32, 0.72, 1.0), metallic=0.08, roughness=0.30, coat=0.25),
        "white_tag": make_material("Mat_White_Tag", (0.92, 0.93, 0.94, 1.0), metallic=0.0, roughness=0.45),
        "rubber_black": make_material("Mat_Rubber_Black", (0.025, 0.028, 0.032, 1.0), metallic=0.05, roughness=0.65),
        "glass_guard": make_material("Mat_Guard_Polycarb", (0.28, 0.48, 0.60, 1.0), metallic=0.1, roughness=0.12, alpha=0.24),
        "hmi_screen": make_material(
            "Mat_HMI_Screen",
            (0.03, 0.09, 0.14, 1.0),
            metallic=0.1,
            roughness=0.12,
            emission=(0.06, 0.68, 0.76, 1.0),
            emission_strength=1.8,
        ),
        "glow_red": make_material(
            "Mat_Glow_Red",
            (0.95, 0.14, 0.08, 1.0),
            roughness=0.2,
            emission=(1.0, 0.16, 0.07, 1.0),
            emission_strength=4.5,
        ),
        "glow_amber": make_material(
            "Mat_Glow_Amber",
            (0.98, 0.68, 0.06, 1.0),
            roughness=0.2,
            emission=(1.0, 0.68, 0.06, 1.0),
            emission_strength=3.8,
        ),
        "glow_green": make_material(
            "Mat_Glow_Green",
            (0.10, 0.90, 0.36, 1.0),
            roughness=0.2,
            emission=(0.10, 0.92, 0.36, 1.0),
            emission_strength=3.5,
        ),
        "pinch_overlay": make_material(
            "Mat_Pinch_Zone_Overlay",
            (0.96, 0.16, 0.08, 1.0),
            roughness=0.2,
            emission=(0.98, 0.22, 0.05, 1.0),
            emission_strength=2.2,
            alpha=0.24,
        ),
        "pinch_wire": make_material(
            "Mat_Pinch_Wire",
            (1.0, 0.45, 0.05, 1.0),
            roughness=0.2,
            emission=(1.0, 0.48, 0.05, 1.0),
            emission_strength=4.2,
        ),
        "beam_red": make_material(
            "Mat_LightCurtain_Beam",
            (1.0, 0.18, 0.12, 1.0),
            emission=(1.0, 0.18, 0.10, 1.0),
            emission_strength=3.8,
            alpha=0.72,
        ),
    }


def build_floor_and_backdrop(mats: dict[str, bpy.types.Material], col: bpy.types.Collection) -> None:
    bpy.ops.mesh.primitive_plane_add(size=28.0, location=(0.0, 0.0, 0.0))
    floor = bpy.context.active_object
    floor.name = "Studio_Floor"
    floor.data.materials.append(mats["floor"])
    link_to(floor, col)

    # ISO 3864 yellow/black diagonal hazard perimeter box around the press footprint
    stripe_w = 0.14
    stripe_h = 0.008
    x_half, y_front, y_back = 1.98, -1.62, 1.18
    add_box("HazardBorder_Front", (x_half * 2 + stripe_w, stripe_w, stripe_h), (0.0, y_front, stripe_h / 2), mats["hazard_stripes"], col, bevel=0.0)
    add_box("HazardBorder_Back", (x_half * 2 + stripe_w, stripe_w, stripe_h), (0.0, y_back, stripe_h / 2), mats["hazard_stripes"], col, bevel=0.0)
    add_box("HazardBorder_Left", (stripe_w, y_back - y_front - stripe_w, stripe_h), (-x_half, (y_front + y_back) / 2, stripe_h / 2), mats["hazard_stripes"], col, bevel=0.0)
    add_box("HazardBorder_Right", (stripe_w, y_back - y_front - stripe_w, stripe_h), (x_half, (y_front + y_back) / 2, stripe_h / 2), mats["hazard_stripes"], col, bevel=0.0)

    # Dark curved studio backdrop wall far behind the press
    bpy.ops.mesh.primitive_plane_add(size=64.0, location=(0.0, 12.0, 8.0), rotation=(math.radians(90.0), 0.0, math.radians(-22.0)))
    wall = bpy.context.active_object
    wall.name = "Studio_Backdrop"
    wall.data.materials.append(mats["backdrop"])
    link_to(wall, col)


def build_press_frame_and_tooling(mats: dict[str, bpy.types.Material], col: bpy.types.Collection) -> dict[str, bpy.types.Object]:
    objs: dict[str, bpy.types.Object] = {}

    # Base foundation bed & anchor feet
    add_box("Press_BasePlate", (2.36, 1.48, 0.14), (0.0, 0.0, 0.07), mats["frame_dark"], col, bevel=0.015)
    for sx in (-1.04, 1.04):
        for sy in (-0.60, 0.60):
            add_cyl(f"AnchorBolt_{sx:.1f}_{sy:.1f}", 0.032, 0.05, (sx, sy, 0.16), mats["machined_steel"], col, verts=6, bevel=0.004)

    # Lower bed pedestal block
    add_box("Press_LowerBed", (2.06, 1.18, 0.78), (0.0, 0.0, 0.53), mats["frame_blue"], col, bevel=0.020)
    add_box("Press_FrontRecessPlate", (1.24, 0.06, 0.50), (0.0, -0.58, 0.52), mats["frame_dark"], col, bevel=0.012)

    # Left & right heavy H-frame upright columns
    for side, sx in (("Left", -0.88), ("Right", 0.88)):
        add_box(f"Column_{side}_Front", (0.28, 0.34, 1.66), (sx, -0.34, 1.75), mats["frame_blue"], col, bevel=0.018)
        add_box(f"Column_{side}_Rear", (0.28, 0.34, 1.66), (sx, 0.34, 1.75), mats["frame_blue"], col, bevel=0.018)
        add_box(f"Column_{side}_TopBridge", (0.28, 1.04, 0.24), (sx, 0.0, 2.46), mats["frame_blue"], col, bevel=0.016)
        add_box(f"Column_{side}_LowBridge", (0.28, 1.04, 0.24), (sx, 0.0, 1.04), mats["frame_blue"], col, bevel=0.016)
        # Side transparent polycarbonate guard inside window
        add_box(f"SideGuard_{side}_Pane", (0.018, 0.42, 1.12), (sx * 1.12, 0.0, 1.75), mats["glass_guard"], col, bevel=0.002)
        add_box(f"SideGuard_{side}_FrameTop", (0.04, 0.48, 0.04), (sx * 1.12, 0.0, 2.33), mats["iso_yellow"], col, bevel=0.004)
        add_box(f"SideGuard_{side}_FrameBot", (0.04, 0.48, 0.04), (sx * 1.12, 0.0, 1.17), mats["iso_yellow"], col, bevel=0.004)

    # Heavy upper crown head
    add_box("Press_Crown", (2.18, 1.24, 0.56), (0.0, 0.0, 2.86), mats["frame_blue"], col, bevel=0.022)
    add_box("Press_CrownTrim", (2.22, 0.08, 0.10), (0.0, -0.60, 2.98), mats["iso_yellow"], col, bevel=0.008)
    add_box("Press_CrownBrandPlate", (0.96, 0.04, 0.20), (0.0, -0.625, 2.79), mats["frame_dark"], col, bevel=0.006)
    # Lifting lugs on top of crown
    for sx in (-0.82, 0.82):
        add_box(f"LiftingLug_{sx:.1f}", (0.08, 0.20, 0.18), (sx, 0.0, 3.22), mats["frame_dark"], col, bevel=0.012)

    # Main top hydraulic cylinder + flange + chrome rod + guide rods
    add_cyl("Hydraulic_MainCylinder", 0.25, 0.72, (0.0, 0.0, 3.48), mats["frame_dark"], col, verts=48, bevel=0.01)
    add_cyl("Hydraulic_CylinderFlange", 0.31, 0.07, (0.0, 0.0, 3.16), mats["machined_steel"], col, verts=48, bevel=0.008)
    add_cyl("Hydraulic_CylinderCap", 0.29, 0.06, (0.0, 0.0, 3.84), mats["machined_steel"], col, verts=48, bevel=0.008)
    for idx in range(8):
        ang = idx * (2.0 * math.pi / 8.0)
        add_cyl(
            f"CylinderBolt_{idx}",
            0.018,
            0.04,
            (0.275 * math.cos(ang), 0.275 * math.sin(ang), 3.20),
            mats["chrome"],
            col,
            verts=6,
            bevel=0.002,
        )

    # Side guide rods (chrome columns)
    for side, sx in (("Left", -0.58), ("Right", 0.58)):
        add_cyl(f"GuideRod_{side}", 0.045, 0.72, (sx, -0.05, 2.26), mats["chrome"], col, verts=32, bevel=0.003)
        add_cyl(f"GuideBushing_{side}", 0.078, 0.12, (sx, -0.05, 2.54), mats["brass"], col, verts=32, bevel=0.006)

    # Lower bolster plate with machined T-slots + lower die
    add_box("Lower_Bolster", (1.44, 0.96, 0.14), (0.0, 0.0, 0.99), mats["machined_steel"], col, bevel=0.010)
    for ty in (-0.30, -0.10, 0.10, 0.30):
        add_box(f"TSlot_{ty:.2f}", (1.45, 0.025, 0.022), (0.0, ty, 1.056), mats["rubber_black"], col, bevel=0.002)
    add_box("Lower_DieShoe", (0.98, 0.66, 0.14), (0.0, 0.0, 1.13), mats["frame_dark"], col, bevel=0.008)
    add_box("Lower_DieBlock", (0.76, 0.46, 0.08), (0.0, 0.0, 1.24), mats["machined_steel"], col, bevel=0.006)
    # Sheet-metal workpiece blank sitting in the lower die
    add_box("Workpiece_Blank", (0.64, 0.34, 0.016), (0.0, 0.0, 1.288), mats["chrome"], col, bevel=0.002)

    # Moving Upper Ram assembly (parented to Empty for crisp animation!)
    ram_empty = bpy.data.objects.new("Upper_Ram_Rig", None)
    ram_empty.location = (0.0, 0.0, 1.92)
    link_to(ram_empty, col)
    objs["ram_rig"] = ram_empty

    piston = add_cyl("Hydraulic_PistonRod", 0.115, 0.95, (0.0, 0.0, 0.56), mats["chrome"], col, verts=48, bevel=0.004)
    piston.parent = ram_empty
    ram_plate = add_box("Upper_Ram_Platen", (1.40, 0.92, 0.22), (0.0, 0.0, 0.0), mats["frame_blue"], col, bevel=0.016)
    ram_plate.parent = ram_empty
    ram_trim = add_box("Upper_Ram_HazardTrim", (1.42, 0.04, 0.07), (0.0, -0.455, -0.055), mats["iso_yellow"], col, bevel=0.004)
    ram_trim.parent = ram_empty
    upper_die_shoe = add_box("Upper_DieShoe", (0.94, 0.62, 0.12), (0.0, 0.0, -0.17), mats["frame_dark"], col, bevel=0.008)
    upper_die_shoe.parent = ram_empty
    upper_die_punch = add_box("Upper_DieBlock", (0.72, 0.42, 0.09), (0.0, 0.0, -0.275), mats["machined_steel"], col, bevel=0.006)
    upper_die_punch.parent = ram_empty

    # Keyframed cycle animation (frame 1 = open hero pose, frame 36 = near-pinch, frame 72 = retracted, frame 96 = LOTO parked)
    ram_empty.location.z = 1.92
    ram_empty.keyframe_insert(data_path="location", index=2, frame=1)
    ram_empty.location.z = 1.66
    ram_empty.keyframe_insert(data_path="location", index=2, frame=36)
    ram_empty.location.z = 1.96
    ram_empty.keyframe_insert(data_path="location", index=2, frame=72)
    ram_empty.location.z = 1.92
    ram_empty.keyframe_insert(data_path="location", index=2, frame=96)

    # Hydraulic supply pipe, isolation ball valve, manifold & pressure gauge on right side of press
    add_box("Hydraulic_Manifold", (0.28, 0.24, 0.30), (1.06, -0.34, 2.28), mats["machined_steel"], col, bevel=0.008)
    add_cyl("Hydraulic_Pipe_Vert", 0.026, 0.90, (1.08, -0.38, 2.75), mats["chrome"], col, verts=24, bevel=0.002)
    add_cyl("Hydraulic_Pipe_Top", 0.026, 0.92, (0.64, -0.38, 3.18), mats["chrome"], col, verts=24, rot=(0.0, math.radians(90.0), 0.0), bevel=0.002)
    add_cyl("Hydraulic_Pipe_Feed", 0.026, 0.62, (1.08, -0.38, 1.84), mats["chrome"], col, verts=24, bevel=0.002)

    # Ball valve with red lockout-ready lever handle (rotated perpendicular = CLOSED for LOTO frame!)
    add_box("Hydraulic_BallValve_Body", (0.11, 0.11, 0.10), (1.08, -0.38, 1.96), mats["brass"], col, bevel=0.006)
    valve_handle = add_box("Hydraulic_BallValve_Handle", (0.22, 0.032, 0.024), (1.16, -0.42, 1.96), mats["iso_red"], col, bevel=0.004)
    valve_handle.rotation_euler = (0.0, 0.0, math.radians(0.0))
    objs["valve_handle"] = valve_handle

    # Analog pressure gauge mounted cleanly facing front-right
    add_cyl("PressureGauge_Bezel", 0.095, 0.048, (1.08, -0.48, 2.28), mats["chrome"], col, verts=36, rot=(math.radians(90.0), 0.0, 0.0), bevel=0.005)
    add_cyl("PressureGauge_Dial", 0.082, 0.052, (1.08, -0.486, 2.28), mats["white_tag"], col, verts=36, rot=(math.radians(90.0), 0.0, 0.0), bevel=0.001)
    # Gauge zero-bar green zone & overpressure red arc indicator ticks
    add_box("Gauge_ZeroMark", (0.012, 0.012, 0.03), (1.035, -0.512, 2.245), mats["iso_green"], col, bevel=0.0, rot=(0.0, math.radians(40.0), 0.0))
    add_box("Gauge_RedMark", (0.012, 0.012, 0.03), (1.125, -0.512, 2.245), mats["iso_red"], col, bevel=0.0, rot=(0.0, math.radians(-40.0), 0.0))
    # Needle pivot at center of gauge dial
    needle_pivot = bpy.data.objects.new("PressureGauge_NeedlePivot", None)
    needle_pivot.location = (1.08, -0.518, 2.28)
    link_to(needle_pivot, col)
    needle = add_box("PressureGauge_Needle", (0.009, 0.008, 0.064), (0.0, 0.0, 0.026), mats["iso_red"], col, bevel=0.001)
    needle.parent = needle_pivot
    # Hero = pressurized (~140 bar pointing upper-right), LOTO = 0 bar (lower-left)
    needle_pivot.rotation_euler = (0.0, math.radians(65.0), 0.0)
    objs["gauge_needle"] = needle_pivot

    return objs


def build_safety_systems(mats: dict[str, bpy.types.Material], col: bpy.types.Collection) -> dict[str, bpy.types.Object]:
    objs: dict[str, bpy.types.Object] = {}

    # 1. Yellow safety light-curtain stanchions + glowing optical beams
    beams_objs: list[bpy.types.Object] = []
    for side, sx in (("Left", -0.84), ("Right", 0.84)):
        add_cyl(f"LightCurtain_Base_{side}", 0.095, 0.04, (sx, -0.82, 0.02), mats["frame_dark"], col, verts=24, bevel=0.004)
        add_box(f"LightCurtain_Post_{side}", (0.075, 0.075, 1.82), (sx, -0.82, 0.93), mats["iso_yellow"], col, bevel=0.008)
        add_box(f"LightCurtain_Lens_{side}", (0.028, 0.032, 0.92), (sx * 0.955, -0.82, 1.38), mats["rubber_black"], col, bevel=0.003)
        add_cyl(f"LightCurtain_Cap_{side}", 0.032, 0.04, (sx, -0.82, 1.86), mats["glow_amber"], col, verts=20, bevel=0.004)
    for idx in range(7):
        bz = 1.02 + idx * 0.12
        beam = add_cyl(
            f"LightCurtain_Beam_{idx}",
            0.0045,
            1.58,
            (0.0, -0.82, bz),
            mats["beam_red"],
            col,
            verts=12,
            rot=(0.0, math.radians(90.0), 0.0),
            bevel=0.0,
        )
        beams_objs.append(beam)
    objs["light_beams"] = beams_objs  # type: ignore

    # 2. Translucent red/amber pinch-point danger zone overlay inside die gap
    pinch_group = bpy.data.objects.new("PinchPoint_Overlay_Rig", None)
    pinch_group.location = (0.0, 0.0, 1.44)
    link_to(pinch_group, col)
    pbox = add_box("PinchZone_GlowVolume", (1.06, 0.62, 0.28), (0.0, 0.0, 0.0), mats["pinch_overlay"], col, bevel=0.006)
    pbox.parent = pinch_group
    # Thin glowing corner rails outlining the pinch zone cleanly
    for sx in (-0.53, 0.53):
        for sy in (-0.31, 0.31):
            rail = add_box(f"PinchRail_V_{sx:.2f}_{sy:.2f}", (0.016, 0.016, 0.29), (sx, sy, 0.0), mats["pinch_wire"], col, bevel=0.002)
            rail.parent = pinch_group
    for sz in (-0.14, 0.14):
        for sy in (-0.31, 0.31):
            rail = add_box(f"PinchRail_H_{sz:.2f}_{sy:.2f}", (1.08, 0.016, 0.016), (0.0, sy, sz), mats["pinch_wire"], col, bevel=0.002)
            rail.parent = pinch_group
    objs["pinch_rig"] = pinch_group

    # 3. Operator Two-Hand Control Pedestal with E-Stop & Stack Light (front-left)
    ped_x, ped_y = -1.28, -1.10
    add_box("Pedestal_Base", (0.46, 0.42, 0.05), (ped_x, ped_y, 0.025), mats["frame_dark"], col, bevel=0.006)
    add_box("Pedestal_Shaft", (0.14, 0.14, 0.92), (ped_x, ped_y, 0.49), mats["frame_dark"], col, bevel=0.010)
    add_box("Pedestal_Console", (0.58, 0.34, 0.18), (ped_x, ped_y - 0.02, 0.99), mats["panel_light"], col, bevel=0.012, rot=(math.radians(24.0), 0.0, 0.0))
    # HMI glowing screen on angled top panel
    add_box("Pedestal_HMI_Screen", (0.28, 0.15, 0.018), (ped_x, ped_y - 0.06, 1.075), mats["hmi_screen"], col, bevel=0.003, rot=(math.radians(24.0), 0.0, 0.0))
    # Two-hand green cycle buttons
    for bx in (-0.21, 0.21):
        add_cyl(f"Pedestal_BtnCollar_{bx:.2f}", 0.038, 0.03, (ped_x + bx, ped_y - 0.06, 1.06), mats["rubber_black"], col, verts=24, rot=(math.radians(24.0), 0.0, 0.0), bevel=0.003)
        add_cyl(f"Pedestal_GreenBtn_{bx:.2f}", 0.028, 0.038, (ped_x + bx, ped_y - 0.066, 1.075), mats["iso_green"], col, verts=24, rot=(math.radians(24.0), 0.0, 0.0), bevel=0.004)
    # Prominent Red Mushroom E-Stop with Yellow Collar
    add_cyl("EStop_YellowCollar", 0.060, 0.024, (ped_x, ped_y - 0.155, 1.015), mats["iso_yellow"], col, verts=32, rot=(math.radians(24.0), 0.0, 0.0), bevel=0.004)
    add_cyl("EStop_Stem", 0.022, 0.042, (ped_x, ped_y - 0.165, 1.038), mats["rubber_black"], col, verts=24, rot=(math.radians(24.0), 0.0, 0.0), bevel=0.002)
    add_cyl("EStop_MushroomCap", 0.048, 0.032, (ped_x, ped_y - 0.175, 1.062), mats["iso_red"], col, verts=32, rot=(math.radians(24.0), 0.0, 0.0), bevel=0.009)

    # Stack light tower mounted on rear-left corner of press crown
    add_cyl("StackLight_Pole", 0.018, 0.42, (-0.98, -0.45, 3.34), mats["machined_steel"], col, verts=20, bevel=0.002)
    add_cyl("StackLight_Green", 0.048, 0.09, (-0.98, -0.45, 3.58), mats["glow_green"], col, verts=28, bevel=0.004)
    add_cyl("StackLight_Amber", 0.048, 0.09, (-0.98, -0.45, 3.675), mats["glow_amber"], col, verts=28, bevel=0.004)
    add_cyl("StackLight_Red", 0.048, 0.09, (-0.98, -0.45, 3.77), mats["glow_red"], col, verts=28, bevel=0.004)

    # 4. Electrical Disconnect Cabinet + LOTO Hasp + Red Padlock + DANGER Tag (right side)
    cab_x, cab_y, cab_z = 1.44, -0.22, 1.38
    add_box("Disconnect_Stand", (0.52, 0.36, 0.72), (cab_x, cab_y, 0.36), mats["frame_dark"], col, bevel=0.010)
    add_box("Disconnect_Cabinet", (0.58, 0.40, 1.24), (cab_x, cab_y, cab_z), mats["panel_light"], col, bevel=0.014)
    add_box("Disconnect_Door", (0.53, 0.032, 1.18), (cab_x, cab_y - 0.21, cab_z), mats["panel_light"], col, bevel=0.008)
    # Dark gasket seam around door
    add_box("Disconnect_Gasket", (0.55, 0.018, 1.20), (cab_x, cab_y - 0.198, cab_z), mats["rubber_black"], col, bevel=0.002)
    # ISO 3864 yellow warning triangle sign with black border/symbol on upper cabinet door
    bpy.ops.mesh.primitive_cylinder_add(vertices=3, radius=0.095, depth=0.012, location=(cab_x, cab_y - 0.230, cab_z + 0.34), rotation=(math.radians(90.0), 0.0, 0.0))
    tri_bg = bpy.context.active_object
    tri_bg.name = "Disconnect_ISO_WarningBorder"
    tri_bg.data.materials.append(mats["rubber_black"])
    link_to(tri_bg, col)
    bpy.ops.mesh.primitive_cylinder_add(vertices=3, radius=0.078, depth=0.014, location=(cab_x, cab_y - 0.232, cab_z + 0.34), rotation=(math.radians(90.0), 0.0, 0.0))
    tri = bpy.context.active_object
    tri.name = "Disconnect_ISO_WarningTriangle"
    tri.data.materials.append(mats["iso_yellow"])
    link_to(tri, col)
    # Minimalist high-voltage exclamation/bolt mark inside triangle
    add_box("Disconnect_ISO_Mark1", (0.016, 0.018, 0.046), (cab_x, cab_y - 0.236, cab_z + 0.352), mats["rubber_black"], col, bevel=0.002)
    add_cyl("Disconnect_ISO_Mark2", 0.011, 0.018, (cab_x, cab_y - 0.236, cab_z + 0.312), mats["rubber_black"], col, verts=16, rot=(math.radians(90.0), 0.0, 0.0), bevel=0.001)

    # Rotary red-on-yellow main disconnect switch (0 deg = HORIZONTAL OFF position)
    sw_x, sw_y, sw_z = cab_x - 0.06, cab_y - 0.236, cab_z + 0.02
    add_box("Disconnect_SwitchPlate", (0.17, 0.020, 0.17), (sw_x, sw_y, sw_z), mats["iso_yellow"], col, bevel=0.006)
    handle_pivot = bpy.data.objects.new("Disconnect_HandlePivot", None)
    handle_pivot.location = (sw_x, sw_y - 0.022, sw_z)
    link_to(handle_pivot, col)
    add_cyl("Disconnect_RotaryKnob", 0.044, 0.034, (0.0, 0.0, 0.0), mats["iso_red"], col, verts=28, rot=(math.radians(90.0), 0.0, 0.0), bevel=0.004).parent = handle_pivot
    handle_bar = add_box("Disconnect_HandleBar", (0.145, 0.032, 0.034), (0.055, -0.020, 0.0), mats["iso_red"], col, bevel=0.005)
    handle_bar.parent = handle_pivot
    handle_pivot.rotation_euler = (0.0, 0.0, 0.0)  # Horizontal = OFF position

    # Steel multi-lock LOTO hasp + red padlock + hanging DANGER tag (tightly connected!)
    hasp = add_torus("LOTO_Hasp_Loop", 0.042, 0.008, (sw_x - 0.005, sw_y - 0.052, sw_z - 0.056), mats["chrome"], col, rot=(0.0, math.radians(90.0), 0.0))
    add_box("LOTO_Hasp_Jaw", (0.038, 0.014, 0.088), (sw_x - 0.005, sw_y - 0.058, sw_z - 0.105), mats["iso_red"], col, bevel=0.003)

    lock_rig = bpy.data.objects.new("LOTO_Padlock_Rig", None)
    lock_rig.location = (sw_x - 0.005, sw_y - 0.068, sw_z - 0.195)
    link_to(lock_rig, col)
    add_torus("LOTO_Padlock_Shackle", 0.030, 0.007, (0.0, 0.0, 0.048), mats["chrome"], col, rot=(math.radians(90.0), 0.0, 0.0)).parent = lock_rig
    add_box("LOTO_Padlock_Body", (0.072, 0.034, 0.082), (0.0, 0.0, -0.005), mats["iso_red"], col, bevel=0.008).parent = lock_rig
    add_box("LOTO_Padlock_Band", (0.074, 0.036, 0.014), (0.0, 0.0, 0.014), mats["white_tag"], col, bevel=0.002).parent = lock_rig
    add_cyl("LOTO_Keyhole", 0.012, 0.008, (0.0, 0.0, -0.047), mats["brass"], col, verts=20, bevel=0.001).parent = lock_rig

    # Hanging DANGER - DO NOT OPERATE tag tied directly to padlock hasp jaw
    tag_rig = bpy.data.objects.new("LOTO_DangerTag_Rig", None)
    tag_rig.location = (sw_x + 0.095, sw_y - 0.055, sw_z - 0.225)
    tag_rig.rotation_euler = (math.radians(-4.0), math.radians(8.0), math.radians(-8.0))
    link_to(tag_rig, col)
    add_box("LOTO_Tag_Card", (0.105, 0.008, 0.190), (0.0, 0.0, 0.0), mats["white_tag"], col, bevel=0.002).parent = tag_rig
    add_box("LOTO_Tag_RedHeader", (0.095, 0.012, 0.054), (0.0, -0.003, 0.054), mats["iso_red"], col, bevel=0.002).parent = tag_rig
    add_box("LOTO_Tag_BlackStripe", (0.095, 0.011, 0.016), (0.0, -0.002, 0.012), mats["rubber_black"], col, bevel=0.001).parent = tag_rig
    add_box("LOTO_Tag_Line1", (0.072, 0.011, 0.010), (0.0, -0.002, -0.022), mats["rubber_black"], col, bevel=0.001).parent = tag_rig
    add_box("LOTO_Tag_Line2", (0.062, 0.011, 0.010), (0.0, -0.002, -0.050), mats["rubber_black"], col, bevel=0.001).parent = tag_rig
    # Nylon cable tie connecting top-left grommet directly up to the red hasp jaw
    add_cyl("LOTO_Tag_Tie", 0.0035, 0.115, (-0.044, -0.002, 0.125), mats["iso_yellow"], col, verts=12, rot=(0.0, math.radians(-42.0), 0.0), bevel=0.0).parent = tag_rig

    # 5. Yellow Mechanical Die Safety Prop Block (repositioned between hero & LOTO frame!)
    block_rig = bpy.data.objects.new("Safety_PropBlock_Rig", None)
    block_rig.location = (1.18, -0.92, 0.24)  # Parked beside press on hero shot
    link_to(block_rig, col)
    add_box("PropBlock_Main", (0.14, 0.14, 0.42), (0.0, 0.0, 0.0), mats["iso_yellow"], col, bevel=0.010).parent = block_rig
    add_box("PropBlock_TopCap", (0.17, 0.17, 0.032), (0.0, 0.0, 0.215), mats["rubber_black"], col, bevel=0.004).parent = block_rig
    add_box("PropBlock_BotCap", (0.17, 0.17, 0.032), (0.0, 0.0, -0.215), mats["rubber_black"], col, bevel=0.004).parent = block_rig
    add_box("PropBlock_Handle", (0.022, 0.07, 0.14), (0.10, 0.0, 0.0), mats["iso_red"], col, bevel=0.004).parent = block_rig
    objs["prop_block"] = block_rig

    # 6. Clean floating ISO 3864 warning triangle marker above pinch zone
    bpy.ops.mesh.primitive_cylinder_add(vertices=3, radius=0.19, depth=0.032, location=(-0.56, -0.78, 2.28), rotation=(math.radians(90.0), 0.0, math.radians(12.0)))
    iso_warn = bpy.context.active_object
    iso_warn.name = "Callout_ISO_Warning_Triangle"
    iso_warn.data.materials.append(mats["iso_yellow"])
    add_bevel(iso_warn, width=0.008, segments=2)
    link_to(iso_warn, col)
    add_box("Callout_ISO_Exclamation_Bar", (0.038, 0.042, 0.12), (-0.56, -0.79, 2.30), mats["rubber_black"], col, bevel=0.004, rot=(0.0, 0.0, math.radians(12.0)))
    add_cyl("Callout_ISO_Exclamation_Dot", 0.024, 0.042, (-0.56, -0.79, 2.20), mats["rubber_black"], col, verts=16, rot=(math.radians(90.0), 0.0, math.radians(12.0)), bevel=0.002)

    return objs


def setup_lighting_and_world() -> None:
    world = bpy.data.worlds.new("IndustrialStudioWorld")
    bpy.context.scene.world = world
    world.use_nodes = True
    bg = world.node_tree.nodes.get("Background")
    if bg:
        bg.inputs["Color"].default_value = (0.055, 0.070, 0.095, 1.0)
        bg.inputs["Strength"].default_value = 0.85

    light_col = get_or_create_collection("Lighting")

    def add_area(name: str, loc: tuple[float, float, float], target: tuple[float, float, float], energy: float, color: tuple[float, float, float], size: float) -> None:
        ld = bpy.data.lights.new(name=name, type="AREA")
        ld.energy = energy
        ld.color = color
        ld.shape = "RECTANGLE"
        ld.size = size
        ld.size_y = size * 0.65
        lo = bpy.data.objects.new(name=name, object_data=ld)
        lo.location = loc
        direction = Vector(target) - Vector(loc)
        lo.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()
        link_to(lo, light_col)

    # Crisp 3-point + top industrial lighting (balanced exposure so ISO red/yellow stay vivid)
    add_area("KeyLight_FrontRight", (4.6, -4.4, 4.8), (0.0, 0.0, 1.6), 680.0, (1.0, 0.96, 0.90), 3.4)
    add_area("FillLight_FrontLeft", (-4.8, -3.5, 3.2), (0.0, 0.0, 1.5), 260.0, (0.68, 0.82, 1.0), 3.8)
    add_area("RimLight_BackTop", (-1.8, 4.2, 5.2), (0.2, 0.0, 1.8), 900.0, (0.45, 0.80, 1.0), 4.0)
    add_area("Overhead_Accent", (0.0, -0.8, 6.2), (0.0, 0.0, 1.3), 280.0, (0.94, 0.97, 1.0), 2.8)


def create_camera(name: str, loc: tuple[float, float, float], target: tuple[float, float, float], lens: float) -> bpy.types.Object:
    cam_col = get_or_create_collection("Cameras")
    cd = bpy.data.cameras.new(name)
    cd.lens = lens
    co = bpy.data.objects.new(name, cd)
    co.location = loc
    direction = Vector(target) - Vector(loc)
    co.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()
    link_to(co, cam_col)
    return co


def configure_render(width: int = 1600, height: int = 900) -> None:
    scene = bpy.context.scene
    scene.render.engine = "BLENDER_EEVEE_NEXT"
    scene.render.resolution_x = width
    scene.render.resolution_y = height
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGBA"
    scene.frame_start = 1
    scene.frame_end = 96
    scene.render.fps = 24

    if hasattr(scene.eevee, "taa_render_samples"):
        scene.eevee.taa_render_samples = 64
    if hasattr(scene.eevee, "use_raytracing"):
        scene.eevee.use_raytracing = True

    scene.view_settings.view_transform = "AgX"
    try:
        scene.view_settings.look = "AgX - Medium High Contrast"
    except TypeError:
        scene.view_settings.look = "None"
    scene.view_settings.exposure = -0.45


def set_hierarchy_render_visibility(obj: bpy.types.Object, hide: bool) -> None:
    obj.hide_render = hide
    for child in obj.children_recursive:
        child.hide_render = hide


def main() -> None:
    flags = parse_extra_args()
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    WORKFLOW_OUT.mkdir(parents=True, exist_ok=True)

    clear_scene()
    mats = build_materials()
    env_col = get_or_create_collection("Environment")
    press_col = get_or_create_collection("HydraulicPress")
    safety_col = get_or_create_collection("SafetySystems")

    build_floor_and_backdrop(mats, env_col)
    press_objs = build_press_frame_and_tooling(mats, press_col)
    safety_objs = build_safety_systems(mats, safety_col)
    setup_lighting_and_world()
    configure_render(1600, 900)

    scene = bpy.context.scene

    # 1. Hero 3/4 establishing shot (full headroom for cylinder + stack light + hazard border)
    cam_hero = create_camera("Camera_Hero", (4.55, -5.85, 3.05), (0.0, -0.05, 1.78), lens=35.0)
    scene.camera = cam_hero
    scene.frame_set(1)
    set_hierarchy_render_visibility(safety_objs["pinch_rig"], False)
    safety_objs["prop_block"].location = (1.18, -0.92, 0.24)
    press_objs["gauge_needle"].rotation_euler = (0.0, math.radians(65.0), 0.0)
    press_objs["valve_handle"].rotation_euler = (0.0, 0.0, math.radians(0.0))
    scene.render.filepath = str(HERO_PNG)
    bpy.ops.render.render(write_still=True)
    print(f"[OK] Rendered hero shot: {HERO_PNG}")

    # 2. LOTO verification close-up shot (pinch zone OFF recursively, gauge at 0 bar, ball valve closed, yellow die block seated!)
    cam_loto = create_camera("Camera_LOTO_Closeup", (2.38, -3.15, 1.85), (0.76, -0.22, 1.56), lens=38.0)
    scene.camera = cam_loto
    scene.frame_set(96)
    set_hierarchy_render_visibility(safety_objs["pinch_rig"], True)
    safety_objs["prop_block"].location = (0.36, -0.18, 1.38)
    press_objs["gauge_needle"].rotation_euler = (0.0, math.radians(-125.0), 0.0)
    press_objs["valve_handle"].rotation_euler = (0.0, 0.0, math.radians(90.0))
    for b in safety_objs["light_beams"]:
        b.hide_render = True
    scene.render.filepath = str(LOTO_PNG)
    bpy.ops.render.render(write_still=True)
    print(f"[OK] Rendered LOTO close-up shot: {LOTO_PNG}")

    # Restore hero camera as active default in saved .blend
    scene.camera = cam_hero
    bpy.ops.wm.save_as_mainfile(filepath=str(BLEND_OUT))
    print(f"[OK] Saved Blender scene: {BLEND_OUT}")

    if flags["render_frames"]:
        frames_dir = WORKFLOW_OUT / "frames"
        frames_dir.mkdir(parents=True, exist_ok=True)
        set_hierarchy_render_visibility(safety_objs["pinch_rig"], False)
        for b in safety_objs["light_beams"]:
            b.hide_render = False
        scene.render.resolution_x = 1280
        scene.render.resolution_y = 720
        scene.render.filepath = str(frames_dir / "frame_")
        bpy.ops.render.render(animation=True)
        print(f"[OK] Rendered animation sequence to {frames_dir}")


if __name__ == "__main__":
    main()

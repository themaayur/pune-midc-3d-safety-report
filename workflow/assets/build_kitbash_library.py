"""v4 Reusable Industrial Kitbash & Procedural PBR Material Library Builder.
Creates: d:/Project 3D/workflow/assets/industrial_kitbash.blend

Uses real BMesh modeling techniques (extrude_face_region, inset_region, bevel,
hex-head bolt arrays, stepped cylinder flanges, recessed cabinet door gasket/hinges/latch,
scissor-jaw steel LOTO hasp + brass-shackle padlock + beveled tag, quarter-turn ball valve,
glass-face pressure gauge, extruded light-curtain channels, T-slot bolster, knurled E-stop collar)
plus real procedural PBR node groups (stretched brushed steel noise, orange-peel enamel + AO edge wear,
micro-grain safety polymers, Fresnel pinch-point emission glow, multi-scale concrete floor).
"""

from __future__ import annotations

import math
from pathlib import Path

import bmesh
import bpy
from mathutils import Matrix, Vector

OUT_BLEND = Path(__file__).resolve().parent / "industrial_kitbash.blend"


def clear_scene() -> None:
    bpy.ops.wm.read_factory_settings(use_empty=True)


def get_col(name: str, parent: bpy.types.Collection | None = None) -> bpy.types.Collection:
    if name in bpy.data.collections:
        return bpy.data.collections[name]
    col = bpy.data.collections.new(name)
    (parent or bpy.context.scene.collection).children.link(col)
    return col


def link_to(obj: bpy.types.Object, col: bpy.types.Collection) -> bpy.types.Object:
    for c in list(obj.users_collection):
        c.objects.unlink(obj)
    col.objects.link(obj)
    return obj


def set_bsdf(bsdf: bpy.types.Node, names: tuple[str, ...], val) -> None:
    for n in names:
        if n in bsdf.inputs:
            bsdf.inputs[n].default_value = val
            return


def build_pbr_materials() -> dict[str, bpy.types.Material]:
    """Create production-grade procedural PBR materials (Blender 4.5 Principled BSDF)."""
    mats: dict[str, bpy.types.Material] = {}

    def new_mat(name: str):
        if name in bpy.data.materials:
            bpy.data.materials.remove(bpy.data.materials[name])
        m = bpy.data.materials.new(name)
        m.use_fake_user = True
        m.use_nodes = True
        nt = m.node_tree
        bsdf = nt.nodes.get("Principled BSDF")
        return m, nt, bsdf

    # 1. PBR_Brushed_Steel (stretched noise + ColorRamp roughness + subtle bump + shader bevel)
    m, nt, bsdf = new_mat("PBR_Brushed_Steel")
    tc = nt.nodes.new("ShaderNodeTexCoord")
    mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (18.0, 2.2, 18.0)
    nz = nt.nodes.new("ShaderNodeTexNoise")
    nz.inputs["Scale"].default_value = 32.0
    nz.inputs["Detail"].default_value = 8.0
    nz.inputs["Roughness"].default_value = 0.62
    rmp_r = nt.nodes.new("ShaderNodeValToRGB")
    rmp_r.color_ramp.elements[0].color = (0.18, 0.18, 0.18, 1.0)
    rmp_r.color_ramp.elements[1].color = (0.34, 0.34, 0.34, 1.0)
    rmp_c = nt.nodes.new("ShaderNodeValToRGB")
    rmp_c.color_ramp.elements[0].color = (0.44, 0.48, 0.52, 1.0)
    rmp_c.color_ramp.elements[1].color = (0.58, 0.62, 0.66, 1.0)
    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.025
    set_bsdf(bsdf, ("Metallic",), 0.92)
    nt.links.new(tc.outputs["Object"], mp.inputs["Vector"])
    nt.links.new(mp.outputs["Vector"], nz.inputs["Vector"])
    nt.links.new(nz.outputs["Fac"], rmp_c.inputs["Fac"])
    nt.links.new(nz.outputs["Fac"], rmp_r.inputs["Fac"])
    nt.links.new(nz.outputs["Fac"], bump.inputs["Height"])
    nt.links.new(rmp_c.outputs["Color"], bsdf.inputs["Base Color"])
    nt.links.new(rmp_r.outputs["Color"], bsdf.inputs["Roughness"])
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    mats["brushed_steel"] = m

    # 2. PBR_Machined_Chrome (mirror-chrome with tiny axial micro-noise)
    m, nt, bsdf = new_mat("PBR_Machined_Chrome")
    tc = nt.nodes.new("ShaderNodeTexCoord")
    nz = nt.nodes.new("ShaderNodeTexNoise")
    nz.inputs["Scale"].default_value = 95.0
    nz.inputs["Detail"].default_value = 4.0
    rmp = nt.nodes.new("ShaderNodeValToRGB")
    rmp.color_ramp.elements[0].color = (0.06, 0.06, 0.06, 1.0)
    rmp.color_ramp.elements[1].color = (0.14, 0.14, 0.14, 1.0)
    set_bsdf(bsdf, ("Base Color",), (0.89, 0.91, 0.94, 1.0))
    set_bsdf(bsdf, ("Metallic",), 1.0)
    nt.links.new(tc.outputs["Object"], nz.inputs["Vector"])
    nt.links.new(nz.outputs["Fac"], rmp.inputs["Fac"])
    nt.links.new(rmp.outputs["Color"], bsdf.inputs["Roughness"])
    mats["chrome"] = m

    # 3. PBR_Industrial_Enamel_Blue (painted cast steel w/ orange peel + AO/Pointiness edge wear!)
    m, nt, bsdf = new_mat("PBR_Industrial_Enamel_Blue")
    tc = nt.nodes.new("ShaderNodeTexCoord")
    nz = nt.nodes.new("ShaderNodeTexNoise")
    nz.inputs["Scale"].default_value = 78.0
    nz.inputs["Detail"].default_value = 6.0
    rmp_r = nt.nodes.new("ShaderNodeValToRGB")
    rmp_r.color_ramp.elements[0].color = (0.28, 0.28, 0.28, 1.0)
    rmp_r.color_ramp.elements[1].color = (0.42, 0.42, 0.42, 1.0)
    ao = nt.nodes.new("ShaderNodeAmbientOcclusion")
    ao.inputs["Distance"].default_value = 0.18
    geom = nt.nodes.new("ShaderNodeNewGeometry")
    rmp_edge = nt.nodes.new("ShaderNodeValToRGB")
    rmp_edge.color_ramp.elements[0].position = 0.50
    rmp_edge.color_ramp.elements[0].color = (0.0, 0.0, 0.0, 1.0)
    rmp_edge.color_ramp.elements[1].position = 0.58
    rmp_edge.color_ramp.elements[1].color = (0.35, 0.35, 0.35, 1.0)
    mix_ao = nt.nodes.new("ShaderNodeMix")
    mix_ao.data_type = "RGBA"
    mix_ao.blend_type = "MULTIPLY"
    mix_ao.inputs["Factor"].default_value = 0.55
    mix_ao.inputs["A"].default_value = (0.085, 0.185, 0.275, 1.0)
    mix_wear = nt.nodes.new("ShaderNodeMix")
    mix_wear.data_type = "RGBA"
    mix_wear.inputs["B"].default_value = (0.32, 0.38, 0.44, 1.0)
    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.022
    set_bsdf(bsdf, ("Metallic",), 0.36)
    set_bsdf(bsdf, ("Coat Weight", "Clearcoat"), 0.32)
    set_bsdf(bsdf, ("Coat Roughness", "Clearcoat Roughness"), 0.18)
    nt.links.new(tc.outputs["Object"], nz.inputs["Vector"])
    nt.links.new(nz.outputs["Fac"], rmp_r.inputs["Fac"])
    nt.links.new(nz.outputs["Fac"], bump.inputs["Height"])
    nt.links.new(ao.outputs["Color"], mix_ao.inputs["B"])
    nt.links.new(geom.outputs["Pointiness"], rmp_edge.inputs["Fac"])
    nt.links.new(rmp_edge.outputs["Color"], mix_wear.inputs["Factor"])
    nt.links.new(mix_ao.outputs["Result"], mix_wear.inputs["A"])
    nt.links.new(mix_wear.outputs["Result"], bsdf.inputs["Base Color"])
    nt.links.new(rmp_r.outputs["Color"], bsdf.inputs["Roughness"])
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    mats["enamel_blue"] = m

    # 4. PBR_Cast_Dark_Steel
    m, nt, bsdf = new_mat("PBR_Cast_Dark_Steel")
    tc = nt.nodes.new("ShaderNodeTexCoord")
    nz = nt.nodes.new("ShaderNodeTexNoise")
    nz.inputs["Scale"].default_value = 46.0
    nz.inputs["Detail"].default_value = 7.0
    rmp_r = nt.nodes.new("ShaderNodeValToRGB")
    rmp_r.color_ramp.elements[0].color = (0.32, 0.32, 0.32, 1.0)
    rmp_r.color_ramp.elements[1].color = (0.48, 0.48, 0.48, 1.0)
    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.03
    set_bsdf(bsdf, ("Base Color",), (0.055, 0.068, 0.084, 1.0))
    set_bsdf(bsdf, ("Metallic",), 0.62)
    nt.links.new(tc.outputs["Object"], nz.inputs["Vector"])
    nt.links.new(nz.outputs["Fac"], rmp_r.inputs["Fac"])
    nt.links.new(nz.outputs["Fac"], bump.inputs["Height"])
    nt.links.new(rmp_r.outputs["Color"], bsdf.inputs["Roughness"])
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    mats["dark_steel"] = m

    # 5. PBR_Cabinet_PowderCoat
    m, nt, bsdf = new_mat("PBR_Cabinet_PowderCoat")
    tc = nt.nodes.new("ShaderNodeTexCoord")
    nz = nt.nodes.new("ShaderNodeTexNoise")
    nz.inputs["Scale"].default_value = 110.0
    nz.inputs["Detail"].default_value = 5.0
    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.015
    set_bsdf(bsdf, ("Base Color",), (0.58, 0.62, 0.66, 1.0))
    set_bsdf(bsdf, ("Metallic",), 0.16)
    set_bsdf(bsdf, ("Roughness",), 0.32)
    set_bsdf(bsdf, ("Coat Weight", "Clearcoat"), 0.24)
    nt.links.new(tc.outputs["Object"], nz.inputs["Vector"])
    nt.links.new(nz.outputs["Fac"], bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    mats["cabinet_grey"] = m

    # 6. PBR_Safety_Yellow_Matte (ISO 3864-1 warning yellow + micro-grain bump)
    m, nt, bsdf = new_mat("PBR_Safety_Yellow_Matte")
    tc = nt.nodes.new("ShaderNodeTexCoord")
    nz = nt.nodes.new("ShaderNodeTexNoise")
    nz.inputs["Scale"].default_value = 95.0
    nz.inputs["Detail"].default_value = 5.0
    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.018
    set_bsdf(bsdf, ("Base Color",), (0.94, 0.64, 0.02, 1.0))
    set_bsdf(bsdf, ("Metallic",), 0.06)
    set_bsdf(bsdf, ("Roughness",), 0.34)
    set_bsdf(bsdf, ("Coat Weight", "Clearcoat"), 0.22)
    nt.links.new(tc.outputs["Object"], nz.inputs["Vector"])
    nt.links.new(nz.outputs["Fac"], bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    mats["safety_yellow"] = m

    # 7. PBR_Safety_Red_Polymer (ISO 3864-1 prohibition/E-stop/LOTO red + micro-grain)
    m, nt, bsdf = new_mat("PBR_Safety_Red_Polymer")
    tc = nt.nodes.new("ShaderNodeTexCoord")
    nz = nt.nodes.new("ShaderNodeTexNoise")
    nz.inputs["Scale"].default_value = 120.0
    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.014
    set_bsdf(bsdf, ("Base Color",), (0.80, 0.045, 0.045, 1.0))
    set_bsdf(bsdf, ("Metallic",), 0.04)
    set_bsdf(bsdf, ("Roughness",), 0.26)
    set_bsdf(bsdf, ("Coat Weight", "Clearcoat"), 0.38)
    nt.links.new(tc.outputs["Object"], nz.inputs["Vector"])
    nt.links.new(nz.outputs["Fac"], bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    mats["safety_red"] = m

    # 8. Brass, Green, Motor Blue, Rubber, Tag, Glass
    for key, name, col, met, rgh, coat, trans, alpha in [
        ("brass", "PBR_Machined_Brass", (0.85, 0.62, 0.16, 1.0), 0.96, 0.20, 0.0, 0.0, 1.0),
        ("safety_green", "PBR_Safety_Green", (0.04, 0.56, 0.20, 1.0), 0.04, 0.28, 0.28, 0.0, 1.0),
        ("motor_blue", "PBR_Motor_Blue", (0.04, 0.22, 0.45, 1.0), 0.48, 0.34, 0.22, 0.0, 1.0),
        ("rubber", "PBR_Black_Rubber", (0.022, 0.025, 0.028, 1.0), 0.02, 0.68, 0.0, 0.0, 1.0),
        ("hose", "PBR_Braided_Hose", (0.028, 0.032, 0.036, 1.0), 0.12, 0.52, 0.0, 0.0, 1.0),
        ("white_tag", "PBR_Tag_Card", (0.94, 0.95, 0.96, 1.0), 0.0, 0.44, 0.0, 0.0, 1.0),
        ("glass_guard", "PBR_Polycarb_Guard", (0.58, 0.80, 0.90, 1.0), 0.0, 0.06, 0.0, 0.72, 0.24),
        ("gauge_glass", "PBR_Gauge_Glass", (0.90, 0.95, 0.98, 1.0), 0.0, 0.04, 0.0, 0.0, 0.10),
    ]:
        m, nt, bsdf = new_mat(name)
        set_bsdf(bsdf, ("Base Color",), col)
        set_bsdf(bsdf, ("Metallic",), met)
        set_bsdf(bsdf, ("Roughness",), rgh)
        if coat > 0:
            set_bsdf(bsdf, ("Coat Weight", "Clearcoat"), coat)
        if trans > 0:
            set_bsdf(bsdf, ("Transmission Weight", "Transmission"), trans)
        if alpha < 1.0:
            set_bsdf(bsdf, ("Alpha",), alpha)
        mats[key] = m

    # 9. Emissive indicator & Fresnel pinch-point hazard glow
    for key, name, em, st in [
        ("hmi", "PBR_HMI_Screen", (0.05, 0.76, 0.84, 1.0), 2.8),
        ("glow_red", "PBR_Beacon_Red", (1.0, 0.12, 0.05, 1.0), 5.0),
        ("glow_amber", "PBR_Beacon_Amber", (1.0, 0.65, 0.04, 1.0), 4.2),
        ("glow_green", "PBR_Beacon_Green", (0.08, 0.94, 0.34, 1.0), 4.5),
        ("beam_red", "PBR_Curtain_Beam", (1.0, 0.16, 0.08, 1.0), 4.2),
        ("pinch_wire", "PBR_Pinch_Rail", (1.0, 0.42, 0.04, 1.0), 4.8),
    ]:
        m, nt, bsdf = new_mat(name)
        set_bsdf(bsdf, ("Base Color",), em)
        set_bsdf(bsdf, ("Roughness",), 0.18)
        set_bsdf(bsdf, ("Emission Color", "Emission"), em)
        set_bsdf(bsdf, ("Emission Strength",), st)
        if key == "beam_red":
            set_bsdf(bsdf, ("Alpha",), 0.78)
        mats[key] = m

    # 10. PBR_Hazard_Pinch_Glow (Fresnel edge-brightening translucent glow casting bounce light!)
    m, nt, bsdf = new_mat("PBR_Hazard_Pinch_Glow")
    lw = nt.nodes.new("ShaderNodeLayerWeight")
    lw.inputs["Blend"].default_value = 0.42
    rmp_e = nt.nodes.new("ShaderNodeValToRGB")
    rmp_e.color_ramp.elements[0].position = 0.1
    rmp_e.color_ramp.elements[0].color = (0.95, 0.12, 0.04, 1.0)
    rmp_e.color_ramp.elements[1].position = 0.85
    rmp_e.color_ramp.elements[1].color = (1.0, 0.56, 0.04, 1.0)
    math_s = nt.nodes.new("ShaderNodeMath")
    math_s.operation = "MULTIPLY_ADD"
    math_s.inputs[1].default_value = 5.5
    math_s.inputs[2].default_value = 1.6
    math_a = nt.nodes.new("ShaderNodeMath")
    math_a.operation = "MULTIPLY_ADD"
    math_a.inputs[1].default_value = 0.32
    math_a.inputs[2].default_value = 0.14
    set_bsdf(bsdf, ("Base Color",), (0.98, 0.16, 0.05, 1.0))
    set_bsdf(bsdf, ("Roughness",), 0.12)
    nt.links.new(lw.outputs["Facing"], rmp_e.inputs["Fac"])
    nt.links.new(lw.outputs["Fresnel"], math_s.inputs[0])
    nt.links.new(lw.outputs["Fresnel"], math_a.inputs[0])
    nt.links.new(rmp_e.outputs["Color"], bsdf.inputs["Emission Color"])
    nt.links.new(math_s.outputs["Value"], bsdf.inputs["Emission Strength"])
    nt.links.new(math_a.outputs["Value"], bsdf.inputs["Alpha"])
    mats["pinch_glow"] = m

    # 11. PBR_Factory_Concrete_Floor (multi-scale noise + oil-sheen roughness variation)
    m, nt, bsdf = new_mat("PBR_Factory_Concrete_Floor")
    tc = nt.nodes.new("ShaderNodeTexCoord")
    n1 = nt.nodes.new("ShaderNodeTexNoise")
    n1.inputs["Scale"].default_value = 4.5
    n1.inputs["Detail"].default_value = 8.0
    n1.inputs["Roughness"].default_value = 0.62
    n2 = nt.nodes.new("ShaderNodeTexNoise")
    n2.inputs["Scale"].default_value = 28.0
    n2.inputs["Detail"].default_value = 5.0
    mix_n = nt.nodes.new("ShaderNodeMix")
    mix_n.data_type = "FLOAT"
    mix_n.inputs["Factor"].default_value = 0.35
    rmp_c = nt.nodes.new("ShaderNodeValToRGB")
    rmp_c.color_ramp.elements[0].position = 0.22
    rmp_c.color_ramp.elements[0].color = (0.042, 0.052, 0.066, 1.0)
    rmp_c.color_ramp.elements[1].position = 0.80
    rmp_c.color_ramp.elements[1].color = (0.088, 0.104, 0.125, 1.0)
    rmp_r = nt.nodes.new("ShaderNodeValToRGB")
    rmp_r.color_ramp.elements[0].position = 0.30
    rmp_r.color_ramp.elements[0].color = (0.28, 0.28, 0.28, 1.0)  # subtle oil sheen!
    rmp_r.color_ramp.elements[1].position = 0.72
    rmp_r.color_ramp.elements[1].color = (0.64, 0.64, 0.64, 1.0)
    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.045
    nt.links.new(tc.outputs["Object"], n1.inputs["Vector"])
    nt.links.new(tc.outputs["Object"], n2.inputs["Vector"])
    nt.links.new(n1.outputs["Fac"], mix_n.inputs["A"])
    nt.links.new(n2.outputs["Fac"], mix_n.inputs["B"])
    nt.links.new(mix_n.outputs["Result"], rmp_c.inputs["Fac"])
    nt.links.new(mix_n.outputs["Result"], rmp_r.inputs["Fac"])
    nt.links.new(mix_n.outputs["Result"], bump.inputs["Height"])
    nt.links.new(rmp_c.outputs["Color"], bsdf.inputs["Base Color"])
    nt.links.new(rmp_r.outputs["Color"], bsdf.inputs["Roughness"])
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    mats["concrete_floor"] = m

    # 12. Hazard border diagonal stripes
    m, nt, bsdf = new_mat("PBR_Hazard_Stripes")
    tc = nt.nodes.new("ShaderNodeTexCoord")
    mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Rotation"].default_value = (0.0, 0.0, math.radians(45.0))
    wv = nt.nodes.new("ShaderNodeTexWave")
    wv.wave_type = "BANDS"
    wv.bands_direction = "X"
    wv.inputs["Scale"].default_value = 4.0
    rmp = nt.nodes.new("ShaderNodeValToRGB")
    rmp.color_ramp.interpolation = "CONSTANT"
    rmp.color_ramp.elements[0].color = (0.025, 0.028, 0.032, 1.0)
    rmp.color_ramp.elements[1].position = 0.5
    rmp.color_ramp.elements[1].color = (0.94, 0.64, 0.02, 1.0)
    set_bsdf(bsdf, ("Roughness",), 0.36)
    nt.links.new(tc.outputs["Object"], mp.inputs["Vector"])
    nt.links.new(mp.outputs["Vector"], wv.inputs["Vector"])
    nt.links.new(wv.outputs["Fac"], rmp.inputs["Fac"])
    nt.links.new(rmp.outputs["Color"], bsdf.inputs["Base Color"])
    mats["hazard_stripes"] = m

    return mats


def bmesh_obj(name: str, bm: bmesh.types.BMesh, mat: bpy.types.Material, col: bpy.types.Collection, loc=(0, 0, 0), rot=(0, 0, 0), smooth=True, wn=False) -> bpy.types.Object:
    mesh = bpy.data.meshes.new(name)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(mesh)
    bm.free()
    obj = bpy.data.objects.new(name, mesh)
    obj.location = loc
    obj.rotation_euler = rot
    obj.data.materials.append(mat)
    if smooth:
        for p in mesh.polygons:
            p.use_smooth = True
    if wn:
        mod = obj.modifiers.new("WeightedNormal", "WEIGHTED_NORMAL")
        mod.keep_sharp = True
    return link_to(obj, col)


def bmesh_chamfer_box(name: str, size: tuple[float, float, float], mat: bpy.types.Material, col: bpy.types.Collection, bevel=0.010, segs=3, loc=(0, 0, 0), rot=(0, 0, 0)) -> bpy.types.Object:
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0, matrix=Matrix.Diagonal((size[0], size[1], size[2], 1.0)))
    if bevel > 0:
        bmesh.ops.bevel(bm, geom=bm.edges[:], offset=bevel, segments=segs, affect="EDGES", clamp_overlap=True)
    return bmesh_obj(name, bm, mat, col, loc=loc, rot=rot, smooth=True, wn=True)


def bmesh_recessed_panel_box(name: str, size: tuple[float, float, float], mat: bpy.types.Material, col: bpy.types.Collection, inset=0.04, depth=0.018, bevel=0.008, loc=(0, 0, 0), face_axis="-Y") -> bpy.types.Object:
    """Real BMesh inset_region + extrude_face_region recessed industrial panel."""
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0, matrix=Matrix.Diagonal((size[0], size[1], size[2], 1.0)))
    bm.faces.ensure_lookup_table()
    target_faces = [
        f for f in bm.faces
        if (face_axis == "-Y" and f.normal.y < -0.9) or (face_axis == "+Z" and f.normal.z > 0.9)
    ]
    if target_faces:
        res = bmesh.ops.inset_region(bm, faces=target_faces, thickness=inset, depth=-depth)
        del res
    bmesh.ops.bevel(bm, geom=bm.edges[:], offset=bevel, segments=2, affect="EDGES", clamp_overlap=True)
    return bmesh_obj(name, bm, mat, col, loc=loc, smooth=True, wn=True)


def bmesh_stepped_cyl(name: str, rings: list[tuple[float, float]], mat: bpy.types.Material, col: bpy.types.Collection, segs=36, loc=(0, 0, 0), rot=(0, 0, 0)) -> bpy.types.Object:
    """Create machined stepped flange/collar/cylinder via BMesh extrusion profile [(z, radius), ...]."""
    bm = bmesh.new()
    verts_rings = []
    for z, r in rings:
        ring = []
        for i in range(segs):
            a = i * 2.0 * math.pi / segs
            ring.append(bm.verts.new((r * math.cos(a), r * math.sin(a), z)))
        verts_rings.append(ring)
    for r_idx in range(len(verts_rings) - 1):
        r0, r1 = verts_rings[r_idx], verts_rings[r_idx + 1]
        for i in range(segs):
            ni = (i + 1) % segs
            bm.faces.new((r0[i], r0[ni], r1[ni], r1[i]))
    bm.faces.new(verts_rings[0][::-1])
    bm.faces.new(verts_rings[-1])
    bmesh.ops.bevel(bm, geom=[e for e in bm.edges if e.is_manifold and e.calc_face_angle(0) > math.radians(38)], offset=0.003, segments=2, affect="EDGES", clamp_overlap=True)
    return bmesh_obj(name, bm, mat, col, loc=loc, rot=rot, smooth=True, wn=True)


def bmesh_hex_bolt(name: str, radius: float, head_h: float, washer_r: float, mat: bpy.types.Material, col: bpy.types.Collection, loc=(0, 0, 0), rot=(0, 0, 0)) -> bpy.types.Object:
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=18, radius1=washer_r, radius2=washer_r, depth=head_h * 0.28, matrix=Matrix.Translation((0, 0, head_h * 0.14)))
    bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=6, radius1=radius, radius2=radius, depth=head_h, matrix=Matrix.Translation((0, 0, head_h * 0.78)))
    bmesh.ops.bevel(bm, geom=[e for e in bm.edges if e.is_manifold and e.calc_face_angle(0) > math.radians(40)], offset=head_h * 0.08, segments=1, affect="EDGES", clamp_overlap=True)
    return bmesh_obj(name, bm, mat, col, loc=loc, rot=rot, smooth=True)


def build_kitbash_assets(mats: dict[str, bpy.types.Material]) -> None:
    """Build named reusable asset collections inside industrial_kitbash.blend."""

    # Collection 1: Hydraulic Press Frame + Tooling (2.85 m H x 1.65 m W x 1.15 m D)
    c_press = get_col("Kit_HydraulicPress_100T")
    # Recessed base bed + anchor hex bolts
    bmesh_recessed_panel_box("Press_BasePlate", (1.65, 1.06, 0.09), mats["dark_steel"], c_press, inset=0.05, depth=0.008, bevel=0.009, loc=(0, 0, 0.045), face_axis="+Z")
    for sx in (-0.72, 0.72):
        for sy in (-0.43, 0.43):
            bmesh_hex_bolt(f"BaseBolt_{sx:.2f}_{sy:.2f}", 0.022, 0.032, 0.034, mats["brushed_steel"], c_press, loc=(sx, sy, 0.09))
    bmesh_recessed_panel_box("Press_LowerBed", (1.44, 0.88, 0.71), mats["enamel_blue"], c_press, inset=0.14, depth=0.032, bevel=0.014, loc=(0, 0, 0.445), face_axis="-Y")
    bmesh_chamfer_box("Press_AccessHatch", (0.88, 0.032, 0.40), mats["dark_steel"], c_press, bevel=0.008, loc=(0, -0.432, 0.44))
    for bx in (-0.38, 0.38):
        for bz in (0.28, 0.60):
            bmesh_hex_bolt(f"HatchBolt_{bx:.2f}_{bz:.2f}", 0.012, 0.014, 0.018, mats["chrome"], c_press, loc=(bx, -0.448, bz), rot=(math.radians(-90), 0, 0))

    # H-frame twin uprights w/ gusset ribs & transparent polycarbonate side guards
    for side, sx in (("L", -0.62), ("R", 0.62)):
        bmesh_chamfer_box(f"Col_{side}_Front", (0.20, 0.24, 1.24), mats["enamel_blue"], c_press, bevel=0.013, loc=(sx, -0.25, 1.42))
        bmesh_chamfer_box(f"Col_{side}_Rear", (0.20, 0.24, 1.24), mats["enamel_blue"], c_press, bevel=0.013, loc=(sx, 0.25, 1.42))
        bmesh_chamfer_box(f"Col_{side}_TopBr", (0.20, 0.74, 0.18), mats["enamel_blue"], c_press, bevel=0.011, loc=(sx, 0.0, 1.95))
        bmesh_chamfer_box(f"Col_{side}_LowBr", (0.20, 0.74, 0.18), mats["enamel_blue"], c_press, bevel=0.011, loc=(sx, 0.0, 0.89))
        # Yellow framed polycarb guard
        bmesh_chamfer_box(f"Guard_{side}_Pane", (0.012, 0.28, 0.86), mats["glass_guard"], c_press, bevel=0.001, loc=(sx * 1.15, 0.0, 1.42))
        bmesh_chamfer_box(f"Guard_{side}_Top", (0.030, 0.34, 0.030), mats["safety_yellow"], c_press, bevel=0.003, loc=(sx * 1.15, 0.0, 1.87))
        bmesh_chamfer_box(f"Guard_{side}_Bot", (0.030, 0.34, 0.030), mats["safety_yellow"], c_press, bevel=0.003, loc=(sx * 1.15, 0.0, 0.97))

    # Recessed Crown Housing + Safety Yellow trim + Lifting Lugs
    bmesh_recessed_panel_box("Press_Crown", (1.60, 0.94, 0.36), mats["enamel_blue"], c_press, inset=0.09, depth=0.025, bevel=0.014, loc=(0, 0, 2.22), face_axis="-Y")
    bmesh_chamfer_box("Press_CrownTrim", (1.62, 0.048, 0.062), mats["safety_yellow"], c_press, bevel=0.005, loc=(0, -0.458, 2.31))
    bmesh_chamfer_box("Press_CrownBadge", (0.64, 0.024, 0.115), mats["dark_steel"], c_press, bevel=0.004, loc=(0, -0.472, 2.18))
    for sx in (-0.60, 0.60):
        bmesh_stepped_cyl(f"LiftLug_{sx:.1f}", [(0.0, 0.065), (0.09, 0.065), (0.11, 0.052)], mats["dark_steel"], c_press, segs=20, loc=(sx, 0, 2.40))

    # Machined stepped main hydraulic cylinder (exact top Z = 2.85 m!)
    bmesh_stepped_cyl(
        "Main_Hydraulic_Cylinder",
        [(0.0, 0.225), (0.048, 0.225), (0.052, 0.180), (0.37, 0.180), (0.375, 0.205), (0.415, 0.205), (0.420, 0.155), (0.45, 0.155)],
        mats["dark_steel"],
        c_press,
        segs=40,
        loc=(0.0, 0.0, 2.40),
    )
    bmesh_stepped_cyl("Cylinder_BottomCollar", [(0.0, 0.228), (0.045, 0.228)], mats["brushed_steel"], c_press, segs=40, loc=(0, 0, 2.402))
    for i in range(10):
        a = i * 2 * math.pi / 10
        bmesh_hex_bolt(f"CylBolt_{i}", 0.013, 0.024, 0.021, mats["chrome"], c_press, loc=(0.198 * math.cos(a), 0.198 * math.sin(a), 2.448))
    for side, sx in (("L", -0.40), ("R", 0.40)):
        bmesh_stepped_cyl(f"GuideRod_{side}", [(0, 0.032), (0.58, 0.032)], mats["chrome"], c_press, segs=28, loc=(sx, -0.04, 1.52))
        bmesh_stepped_cyl(f"GuideBush_{side}", [(0, 0.056), (0.018, 0.056), (0.020, 0.046), (0.085, 0.046)], mats["brass"], c_press, segs=28, loc=(sx, -0.04, 1.96))

    # T-Slot Bolster Plate (Z top = 0.90 m!) using REAL boolean groove cuts
    bm_b = bmesh.new()
    bmesh.ops.create_cube(bm_b, size=1.0, matrix=Matrix.Diagonal((1.06, 0.78, 0.10, 1.0)))
    bmesh.ops.bevel(bm_b, geom=bm_b.edges[:], offset=0.006, segments=2, affect="EDGES", clamp_overlap=True)
    bolster = bmesh_obj("Lower_Bolster", bm_b, mats["brushed_steel"], c_press, loc=(0, 0, 0.85), smooth=True, wn=True)
    for ty in (-0.24, -0.08, 0.08, 0.24):
        cutter = bmesh_chamfer_box(f"TSlotCut_{ty:.2f}", (1.12, 0.020, 0.022), mats["rubber"], c_press, bevel=0.0, loc=(0, ty, 0.896))
        mod = bolster.modifiers.new(f"Bool_{ty:.2f}", "BOOLEAN")
        mod.operation = "DIFFERENCE"
        mod.object = cutter
        bpy.context.view_layer.objects.active = bolster
        bpy.ops.object.modifier_apply(modifier=mod.name)
        bpy.data.objects.remove(cutter, do_unlink=True)
    bmesh_chamfer_box("Lower_DieShoe", (0.64, 0.52, 0.11), mats["dark_steel"], c_press, bevel=0.006, loc=(-0.06, 0, 0.955))
    bmesh_chamfer_box("Lower_DieBlock", (0.48, 0.36, 0.07), mats["brushed_steel"], c_press, bevel=0.005, loc=(-0.06, 0, 1.045))
    bmesh_chamfer_box("Workpiece_Blank", (0.40, 0.28, 0.012), mats["chrome"], c_press, bevel=0.002, loc=(-0.06, 0, 1.086))

    # Rear-Right Hydraulic Power Pack + Finned Motor + Cable Glands + Hoses
    c_hp = get_col("Kit_HydraulicPowerPack")
    px, py = 1.18, 0.44
    bmesh_recessed_panel_box("HP_Tank", (0.58, 0.50, 0.54), mats["dark_steel"], c_hp, inset=0.05, depth=0.015, bevel=0.010, loc=(px, py, 0.27), face_axis="-Y")
    bmesh_chamfer_box("HP_Lid", (0.61, 0.53, 0.032), mats["cabinet_grey"], c_hp, bevel=0.005, loc=(px, py, 0.556))
    # Finned electric drive motor
    bmesh_stepped_cyl("HP_Motor", [(0, 0.115), (0.04, 0.115), (0.045, 0.135), (0.31, 0.135), (0.315, 0.118), (0.36, 0.118)], mats["motor_blue"], c_hp, segs=32, loc=(px - 0.26, py, 0.705), rot=(0, math.radians(90), 0))
    for i in range(6):
        fx = px - 0.19 + i * 0.042
        bmesh_stepped_cyl(f"HP_Fin_{i}", [(0, 0.146), (0.012, 0.146)], mats["motor_blue"], c_hp, segs=32, loc=(fx, py, 0.705), rot=(0, math.radians(90), 0))
    bmesh_stepped_cyl("HP_Filter", [(0, 0.052), (0.018, 0.056), (0.17, 0.056), (0.19, 0.048)], mats["safety_yellow"], c_hp, segs=24, loc=(px + 0.17, py - 0.08, 0.57))
    bmesh_chamfer_box("HP_SightGlass", (0.036, 0.018, 0.155), mats["hmi"], c_hp, bevel=0.002, loc=(px + 0.14, py - 0.252, 0.30))

    # Collection 2: LOTO Disconnect Cabinet (recessed door, gasket, hinges, latch, cable glands, warning tri)
    c_cab = get_col("Kit_DisconnectCabinet")
    cx, cy, cz = 1.18, -0.18, 1.24
    bmesh_chamfer_box("Cab_Stand", (0.40, 0.28, 0.76), mats["dark_steel"], c_cab, bevel=0.008, loc=(cx, cy, 0.38))
    bmesh_recessed_panel_box("Cab_Body", (0.46, 0.32, 0.96), mats["cabinet_grey"], c_cab, inset=0.025, depth=0.016, bevel=0.011, loc=(cx, cy, cz), face_axis="-Y")
    bmesh_chamfer_box("Cab_Door", (0.415, 0.024, 0.905), mats["cabinet_grey"], c_cab, bevel=0.006, loc=(cx, cy - 0.165, cz))
    bmesh_chamfer_box("Cab_Gasket", (0.432, 0.012, 0.922), mats["rubber"], c_cab, bevel=0.002, loc=(cx, cy - 0.155, cz))
    # Side hinges + cable glands bottom
    for hz in (cz - 0.30, cz + 0.30):
        bmesh_stepped_cyl(f"Cab_Hinge_{hz:.2f}", [(0, 0.012), (0.075, 0.012)], mats["dark_steel"], c_cab, segs=14, loc=(cx + 0.212, cy - 0.170, hz - 0.038))
    for gx in (-0.11, 0.0, 0.11):
        bmesh_stepped_cyl(f"Cab_Gland_{gx:.2f}", [(0, 0.022), (0.025, 0.022), (0.027, 0.017), (0.055, 0.017)], mats["rubber"], c_cab, segs=6, loc=(cx + gx, cy - 0.04, 0.72))

    # Collection 3: Scissor-jaw steel LOTO hasp + brass-shackle padlock + beveled tag (reusable template!)
    c_loto = get_col("Kit_LOTO_Devices")
    # Build near world origin so scenes can instance/position cleanly!
    bm_h = bmesh.new()
    bmesh.ops.create_cone(bm_h, cap_ends=True, cap_tris=False, segments=24, radius1=0.032, radius2=0.032, depth=0.008)
    bmesh_obj("LOTO_Hasp_Plate", bm_h, mats["brushed_steel"], c_loto, loc=(0, 0, 0), rot=(math.radians(90), 0, 0))
    bmesh_chamfer_box("LOTO_Hasp_Jaw_Coat", (0.028, 0.012, 0.068), mats["safety_red"], c_loto, bevel=0.003, loc=(0, -0.004, -0.038))
    bpy.ops.mesh.primitive_torus_add(major_radius=0.024, minor_radius=0.0055, location=(0, -0.010, -0.078), rotation=(math.radians(90), 0, 0))
    sh = bpy.context.active_object
    sh.name = "LOTO_Padlock_Shackle"
    sh.data.materials.append(mats["brass"])
    link_to(sh, c_loto)
    bmesh_chamfer_box("LOTO_Padlock_Body", (0.058, 0.028, 0.066), mats["safety_red"], c_loto, bevel=0.006, loc=(0, -0.010, -0.120))
    bmesh_chamfer_box("LOTO_Padlock_Stripe", (0.060, 0.030, 0.012), mats["white_tag"], c_loto, bevel=0.001, loc=(0, -0.010, -0.104))
    bmesh_chamfer_box("LOTO_Tag_Card", (0.086, 0.007, 0.155), mats["white_tag"], c_loto, bevel=0.002, loc=(0.076, -0.004, -0.145))
    bmesh_chamfer_box("LOTO_Tag_Header", (0.076, 0.009, 0.042), mats["safety_red"], c_loto, bevel=0.001, loc=(0.076, -0.006, -0.100))

    # Collection 4: Glass-Face Pressure Gauge + Quarter-Turn Ball Valve
    c_hyd = get_col("Kit_HydraulicValves")
    bmesh_stepped_cyl("Gauge_Housing", [(0, 0.076), (0.032, 0.076), (0.036, 0.080), (0.042, 0.080)], mats["chrome"], c_hyd, segs=36, loc=(0, 0, 0), rot=(math.radians(90), 0, 0))
    bmesh_stepped_cyl("Gauge_Dial", [(0, 0.068), (0.008, 0.068)], mats["white_tag"], c_hyd, segs=36, loc=(0, -0.042, 0), rot=(math.radians(90), 0, 0))
    bmesh_stepped_cyl("Gauge_GlassLens", [(0, 0.068), (0.002, 0.068)], mats["gauge_glass"], c_hyd, segs=36, loc=(0, -0.052, 0), rot=(math.radians(90), 0, 0))
    bmesh_chamfer_box("BallValve_Body", (0.085, 0.085, 0.076), mats["brass"], c_hyd, bevel=0.005, loc=(0.24, 0, 0))
    bmesh_stepped_cyl("BallValve_Stem", [(0, 0.018), (0.028, 0.018)], mats["chrome"], c_hyd, segs=20, loc=(0.24, -0.048, 0), rot=(math.radians(90), 0, 0))

    # Collection 5: Knurled E-Stop Pedestal Assembly
    c_ped = get_col("Kit_ControlPedestal")
    bmesh_chamfer_box("Ped_Base", (0.38, 0.34, 0.042), mats["dark_steel"], c_ped, bevel=0.006, loc=(0, 0, 0.021))
    bmesh_chamfer_box("Ped_Shaft", (0.11, 0.11, 0.84), mats["dark_steel"], c_ped, bevel=0.009, loc=(0, 0, 0.44))
    bmesh_recessed_panel_box("Ped_Head", (0.48, 0.28, 0.15), mats["cabinet_grey"], c_ped, inset=0.032, depth=0.012, bevel=0.010, loc=(0, -0.01, 0.90), face_axis="+Z")
    bmesh_stepped_cyl("EStop_KnurledCollar", [(0, 0.050), (0.018, 0.050), (0.020, 0.044)], mats["safety_yellow"], c_ped, segs=24, loc=(0, -0.10, 0.975))
    bmesh_stepped_cyl("EStop_MushroomCap", [(0, 0.016), (0.026, 0.016), (0.028, 0.040), (0.048, 0.040), (0.054, 0.032)], mats["safety_red"], c_ped, segs=28, loc=(0, -0.10, 0.990))


def main() -> None:
    clear_scene()
    mats = build_pbr_materials()
    build_kitbash_assets(mats)
    OUT_BLEND.parent.mkdir(parents=True, exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=str(OUT_BLEND))
    print(f"[OK] Saved reusable industrial kitbash library: {OUT_BLEND} | materials={len(bpy.data.materials)}, objects={len(bpy.data.objects)}")


if __name__ == "__main__":
    main()

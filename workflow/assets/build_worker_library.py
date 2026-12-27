"""v4 Reusable Armature-Rigged Industrial Worker Library Builder.
Creates: d:/Project 3D/workflow/assets/worker_library.blend

Builds 3 distinct 1.72 m stylized-realistic industrial workers in named collections:
- Worker_Operator        (Hi-vis lime vest, yellow hard hat, safety glasses)
- Worker_MaintenanceTech (High-vis orange vest, white hard hat, side tool pouch)
- Worker_EHSSupervisor   (Royal-blue vest w/ reflective bands, green/white hard hat, clipboard)

Each character uses a clean hierarchical Blender Armature:
  Pelvis -> Spine -> Chest -> Neck -> Head
  Chest  -> UpperArm.L/R -> Forearm.L/R -> Hand.L/R
  Pelvis -> Thigh.L/R -> Shin.L/R -> Foot.L/R
"""

from __future__ import annotations

import math
from pathlib import Path

import bmesh
import bpy
from mathutils import Matrix, Vector

OUT_BLEND = Path(__file__).resolve().parent / "worker_library.blend"


def clear_scene() -> None:
    bpy.ops.wm.read_factory_settings(use_empty=True)


def set_bsdf(bsdf: bpy.types.Node, names: tuple[str, ...], val) -> None:
    for n in names:
        if n in bsdf.inputs:
            bsdf.inputs[n].default_value = val
            return


def make_mat(name: str, color, roughness=0.65, metallic=0.0, coat=0.0, emission=None, em_s=0.0, trans=0.0, alpha=1.0) -> bpy.types.Material:
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    bsdf = m.node_tree.nodes.get("Principled BSDF")
    set_bsdf(bsdf, ("Base Color",), color)
    set_bsdf(bsdf, ("Roughness",), roughness)
    set_bsdf(bsdf, ("Metallic",), metallic)
    if coat > 0:
        set_bsdf(bsdf, ("Coat Weight", "Clearcoat"), coat)
    if emission and em_s > 0:
        set_bsdf(bsdf, ("Emission Color", "Emission"), emission)
        set_bsdf(bsdf, ("Emission Strength",), em_s)
    if trans > 0:
        set_bsdf(bsdf, ("Transmission Weight", "Transmission"), trans)
    if alpha < 1.0:
        set_bsdf(bsdf, ("Alpha",), alpha)
    return m


def link_to(obj: bpy.types.Object, col: bpy.types.Collection) -> bpy.types.Object:
    for c in list(obj.users_collection):
        c.objects.unlink(obj)
    col.objects.link(obj)
    return obj


def bm_to_obj(name: str, bm: bmesh.types.BMesh, mat: bpy.types.Material, col: bpy.types.Collection) -> bpy.types.Object:
    mesh = bpy.data.meshes.new(name)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(mesh)
    bm.free()
    obj = bpy.data.objects.new(name, mesh)
    obj.data.materials.append(mat)
    for p in mesh.polygons:
        p.use_smooth = True
    return link_to(obj, col)


def create_tapered_limb(name: str, r_top: float, r_bot: float, length: float, center: tuple[float, float, float], mat: bpy.types.Material, col: bpy.types.Collection, segs=22) -> bpy.types.Object:
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=segs, radius1=r_bot, radius2=r_top, depth=length, matrix=Matrix.Translation(center))
    bmesh.ops.bevel(bm, geom=[e for e in bm.edges if e.is_manifold and e.calc_face_angle(0) > math.radians(40)], offset=min(r_top, r_bot) * 0.22, segments=2, affect="EDGES", clamp_overlap=True)
    return bm_to_obj(name, bm, mat, col)


def create_bevel_box(name: str, size, center, mat: bpy.types.Material, col: bpy.types.Collection, bevel=0.025, segs=3) -> bpy.types.Object:
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0, matrix=Matrix.Translation(center) @ Matrix.Diagonal((size[0], size[1], size[2], 1.0)))
    bmesh.ops.bevel(bm, geom=bm.edges[:], offset=bevel, segments=segs, affect="EDGES", clamp_overlap=True)
    return bm_to_obj(name, bm, mat, col)


def parent_to_bone(obj: bpy.types.Object, arm: bpy.types.Object, bone_name: str) -> None:
    """Attach mesh to Armature bone using exact Blender 4.5 rest-tail matrix (zero exploded limbs!)."""
    obj.parent = arm
    obj.parent_type = "BONE"
    obj.parent_bone = bone_name
    bone = arm.data.bones[bone_name]
    bpy.context.view_layer.update()
    # In Blender BONE parenting, child transform is relative to bone tail with bone's local orientation.
    tail_mat = bone.matrix_local @ Matrix.Translation((0.0, bone.length, 0.0))
    obj.matrix_parent_inverse = (arm.matrix_world @ tail_mat).inverted()
    obj.matrix_world = arm.matrix_world


def build_worker_variant(
    col_name: str,
    offset_x: float,
    vest_color,
    hat_color,
    shirt_color,
    prop_type: str,
) -> bpy.types.Object:
    col = bpy.data.collections.new(col_name)
    bpy.context.scene.collection.children.link(col)

    mat_skin = make_mat("W_Skin", (0.54, 0.35, 0.23, 1.0), roughness=0.56)
    mat_pants = make_mat("W_Pants", (0.075, 0.090, 0.118, 1.0), roughness=0.80)
    mat_boot = make_mat("W_Boot", (0.024, 0.026, 0.030, 1.0), roughness=0.62)
    mat_shirt = make_mat(f"{col_name}_Shirt", shirt_color, roughness=0.78)
    mat_vest = make_mat(f"{col_name}_Vest", vest_color, roughness=0.52)
    mat_hat = make_mat(f"{col_name}_HardHat", hat_color, roughness=0.22, coat=0.45)
    mat_ref = make_mat("W_Reflective", (0.86, 0.90, 0.94, 1.0), roughness=0.20, metallic=0.82, emission=(0.75, 0.85, 0.92, 1.0), em_s=0.40)
    mat_glove = make_mat("W_Gloves", (0.14, 0.16, 0.20, 1.0), roughness=0.70)
    mat_visor = make_mat("W_SafetyVisor", (0.68, 0.88, 0.98, 1.0), roughness=0.06, trans=0.72, alpha=0.42)
    mat_pouch = make_mat("W_ToolPouch", (0.18, 0.12, 0.07, 1.0), roughness=0.72)
    mat_board = make_mat("W_Clipboard", (0.06, 0.22, 0.34, 1.0), roughness=0.42)
    mat_paper = make_mat("W_Paper", (0.94, 0.95, 0.96, 1.0), roughness=0.65)

    # Create clean humanoid Armature (1.72 m tall, boots Z=0.0, facing +Y!)
    arm_data = bpy.data.armatures.new(f"{col_name}_ArmatureData")
    arm = bpy.data.objects.new(f"{col_name}_Rig", arm_data)
    arm.location = (offset_x, 0.0, 0.0)
    link_to(arm, col)
    bpy.context.view_layer.objects.active = arm
    bpy.ops.object.mode_set(mode="EDIT")
    eb = arm_data.edit_bones

    def add_bone(name: str, head, tail, parent=None):
        b = eb.new(name)
        b.head = Vector(head)
        b.tail = Vector(tail)
        if parent:
            b.parent = eb[parent]
        return b

    add_bone("Pelvis", (0, 0, 0.86), (0, 0, 0.98))
    add_bone("Spine", (0, 0, 0.98), (0, 0, 1.18), "Pelvis")
    add_bone("Chest", (0, 0, 1.18), (0, 0, 1.42), "Spine")
    add_bone("Neck", (0, 0, 1.42), (0, 0, 1.49), "Chest")
    add_bone("Head", (0, 0, 1.49), (0, 0, 1.72), "Neck")

    for side, sx in (("L", -1.0), ("R", 1.0)):
        add_bone(f"UpperArm.{side}", (sx * 0.225, 0, 1.38), (sx * 0.225, 0, 1.10), "Chest")
        add_bone(f"Forearm.{side}", (sx * 0.225, 0, 1.10), (sx * 0.225, 0, 0.84), f"UpperArm.{side}")
        add_bone(f"Hand.{side}", (sx * 0.225, 0, 0.84), (sx * 0.225, 0.02, 0.72), f"Forearm.{side}")

        add_bone(f"Thigh.{side}", (sx * 0.095, 0, 0.86), (sx * 0.095, 0, 0.45), "Pelvis")
        add_bone(f"Shin.{side}", (sx * 0.095, 0, 0.45), (sx * 0.095, 0, 0.09), f"Thigh.{side}")
        add_bone(f"Foot.{side}", (sx * 0.095, 0, 0.05), (sx * 0.095, 0.14, 0.04), f"Shin.{side}")

    bpy.ops.object.mode_set(mode="OBJECT")

    # Helper to attach mesh in armature local coordinates
    def attach(obj: bpy.types.Object, bone_name: str):
        parent_to_bone(obj, arm, bone_name)

    # Pelvis / waist
    attach(create_bevel_box(f"{col_name}_Pelvis", (0.31, 0.21, 0.13), (0, 0, 0.90), mat_pants, col, bevel=0.036), "Pelvis")
    # Spine + Chest shirt + Hi-Vis Vest w/ pockets & reflective bands
    attach(create_bevel_box(f"{col_name}_WaistShirt", (0.34, 0.21, 0.22), (0, 0, 1.07), mat_shirt, col, bevel=0.042), "Spine")
    attach(create_bevel_box(f"{col_name}_TorsoVest", (0.385, 0.236, 0.41), (0, 0, 1.21), mat_vest, col, bevel=0.040), "Chest")
    # Reflective silver bands & vertical straps
    attach(create_bevel_box(f"{col_name}_RefLow", (0.394, 0.244, 0.036), (0, 0, 1.09), mat_ref, col, bevel=0.004), "Chest")
    attach(create_bevel_box(f"{col_name}_RefMid", (0.394, 0.244, 0.036), (0, 0, 1.21), mat_ref, col, bevel=0.004), "Chest")
    for sx in (-0.115, 0.115):
        attach(create_bevel_box(f"{col_name}_RefStrap_{sx:.2f}", (0.036, 0.248, 0.39), (sx, 0, 1.22), mat_ref, col, bevel=0.003), "Chest")
    # Front chest pockets
    for sx in (-0.115, 0.115):
        attach(create_bevel_box(f"{col_name}_Pocket_{sx:.2f}", (0.088, 0.020, 0.095), (sx, 0.118, 1.15), mat_vest, col, bevel=0.005), "Chest")
    # Shoulder yoke collar
    attach(create_bevel_box(f"{col_name}_Collar", (0.20, 0.18, 0.05), (0, 0, 1.42), mat_shirt, col, bevel=0.015), "Chest")

    # Neck, Head, Safety Glasses, Hard Hat (top ~1.72 m!)
    attach(create_tapered_limb(f"{col_name}_Neck", 0.052, 0.058, 0.10, (0, 0, 1.46), mat_skin, col), "Neck")
    bm_h = bmesh.new()
    bmesh.ops.create_uvsphere(bm_h, u_segments=24, v_segments=16, radius=0.104, matrix=Matrix.Translation((0, 0.01, 1.585)) @ Matrix.Diagonal((0.92, 1.0, 1.12, 1.0)))
    attach(bm_to_obj(f"{col_name}_Head", bm_h, mat_skin, col), "Head")
    attach(create_bevel_box(f"{col_name}_Visor", (0.162, 0.062, 0.046), (0, 0.086, 1.592), mat_visor, col, bevel=0.009), "Head")
    attach(create_bevel_box(f"{col_name}_VisorBar", (0.168, 0.018, 0.012), (0, 0.092, 1.616), mat_boot, col, bevel=0.002), "Head")
    # Hard hat dome + brim + vent ridge
    bm_hh = bmesh.new()
    bmesh.ops.create_uvsphere(bm_hh, u_segments=28, v_segments=16, radius=0.126, matrix=Matrix.Translation((0, 0.005, 1.646)) @ Matrix.Diagonal((0.96, 1.08, 0.68, 1.0)))
    attach(bm_to_obj(f"{col_name}_HardHatDome", bm_hh, mat_hat, col), "Head")
    attach(create_bevel_box(f"{col_name}_HardHatRidge", (0.042, 0.18, 0.024), (0, 0.005, 1.716), mat_hat, col, bevel=0.008), "Head")
    attach(create_tapered_limb(f"{col_name}_HardHatBrim", 0.138, 0.142, 0.015, (0, 0.036, 1.638), mat_hat, col, segs=28), "Head")

    # Limbs (contoured tapered sleeves, pants, treaded boots, gloves!)
    for side, sx in (("L", -1.0), ("R", 1.0)):
        attach(create_tapered_limb(f"{col_name}_UpperArm_{side}", 0.062, 0.050, 0.28, (sx * 0.225, 0, 1.24), mat_shirt, col), f"UpperArm.{side}")
        attach(create_tapered_limb(f"{col_name}_Forearm_{side}", 0.048, 0.038, 0.26, (sx * 0.225, 0, 0.97), mat_skin, col), f"Forearm.{side}")
        attach(create_bevel_box(f"{col_name}_Glove_{side}", (0.068, 0.088, 0.11), (sx * 0.225, 0.010, 0.785), mat_glove, col, bevel=0.018), f"Hand.{side}")
        attach(create_tapered_limb(f"{col_name}_Thigh_{side}", 0.078, 0.062, 0.40, (sx * 0.095, 0, 0.66), mat_pants, col), f"Thigh.{side}")
        attach(create_tapered_limb(f"{col_name}_Shin_{side}", 0.060, 0.048, 0.36, (sx * 0.095, 0, 0.27), mat_pants, col), f"Shin.{side}")
        # Treaded boot (bottom sits cleanly at Z = 0.0!)
        attach(create_bevel_box(f"{col_name}_Boot_{side}", (0.106, 0.235, 0.092), (sx * 0.095, 0.052, 0.046), mat_boot, col, bevel=0.018), f"Foot.{side}")

    # Distinct variant props
    if prop_type == "tool_pouch":
        attach(create_bevel_box(f"{col_name}_ToolPouch", (0.085, 0.125, 0.165), (0.195, -0.02, 0.88), mat_pouch, col, bevel=0.014), "Pelvis")
        attach(create_tapered_limb(f"{col_name}_WrenchHandle", 0.012, 0.012, 0.14, (0.21, 0.01, 0.99), mat_ref, col, segs=12), "Pelvis")
    elif prop_type == "clipboard":
        attach(create_bevel_box(f"{col_name}_Clipboard", (0.18, 0.016, 0.25), (-0.23, 0.09, 0.82), mat_board, col, bevel=0.004), "Hand.L")
        attach(create_bevel_box(f"{col_name}_ClipboardPaper", (0.155, 0.006, 0.21), (-0.23, 0.101, 0.82), mat_paper, col, bevel=0.001), "Hand.L")

    return arm


def main() -> None:
    clear_scene()
    build_worker_variant(
        "Worker_Operator",
        offset_x=-1.4,
        vest_color=(0.76, 0.96, 0.04, 1.0),
        hat_color=(0.95, 0.66, 0.02, 1.0),
        shirt_color=(0.06, 0.12, 0.24, 1.0),
        prop_type="none",
    )
    build_worker_variant(
        "Worker_MaintenanceTech",
        offset_x=0.0,
        vest_color=(0.98, 0.36, 0.03, 1.0),
        hat_color=(0.94, 0.95, 0.96, 1.0),
        shirt_color=(0.09, 0.14, 0.22, 1.0),
        prop_type="tool_pouch",
    )
    build_worker_variant(
        "Worker_EHSSupervisor",
        offset_x=1.4,
        vest_color=(0.06, 0.36, 0.82, 1.0),
        hat_color=(0.06, 0.62, 0.24, 1.0),
        shirt_color=(0.14, 0.18, 0.26, 1.0),
        prop_type="clipboard",
    )
    OUT_BLEND.parent.mkdir(parents=True, exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=str(OUT_BLEND))
    print(f"[OK] Saved reusable 3-worker armature library: {OUT_BLEND} | collections={len(bpy.data.collections)}, objects={len(bpy.data.objects)}")


if __name__ == "__main__":
    main()

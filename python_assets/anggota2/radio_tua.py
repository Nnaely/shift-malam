"""
Aset Python Blender — B-03: radio_tua (Simple)
Anggota 2: Hasbi Wirya Al Faza (251511012 / ElFazaa)
Game: UNPLUGGED (Level 2 — Lorong Kamar & Ruang Jaga)
"""

import math
import os
import bpy


def clear_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def make_material(name, color, roughness=0.8, metallic=0.0):
    mat = bpy.data.materials.new(name=name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = (*color, 1.0)
    bsdf.inputs["Roughness"].default_value = roughness
    bsdf.inputs["Metallic"].default_value = metallic
    return mat


def add_box(name, size, location, material, rotation=(0.0, 0.0, 0.0)):
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=location, rotation=rotation)
    obj = bpy.context.active_object
    obj.name = name
    obj.scale = size
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    obj.data.materials.append(material)
    return obj


def add_cylinder(name, radius, depth, location, rotation, material, vertices=12):
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=vertices,
        radius=radius,
        depth=depth,
        location=location,
        rotation=rotation,
    )
    obj = bpy.context.active_object
    obj.name = name
    obj.data.materials.append(material)
    return obj


def build_radio_tua():
    mat_badan = make_material("Radio_Kayu", (0.18, 0.10, 0.06), roughness=0.85)
    mat_speaker = make_material("Radio_Speaker", (0.10, 0.10, 0.10), roughness=0.90)
    mat_knop = make_material("Radio_Knop", (0.28, 0.26, 0.22), roughness=0.55, metallic=0.4)
    mat_antena = make_material("Radio_Antena", (0.45, 0.45, 0.48), roughness=0.40, metallic=0.85)

    parts = [
        # Badan utama radio (0.36m x 0.16m x 0.22m)
        add_box("Badan_Radio", (0.36, 0.16, 0.22), (0.0, 0.0, 0.11), mat_badan),
        # Kotak speaker di depan kiri (+Y)
        add_box("Speaker", (0.18, 0.015, 0.15), (-0.06, 0.082, 0.11), mat_speaker),
        # Dua knop putar di depan kanan
        add_cylinder("Knop_Atas", 0.022, 0.02, (0.10, 0.088, 0.14), (math.radians(90), 0.0, 0.0), mat_knop),
        add_cylinder("Knop_Bawah", 0.022, 0.02, (0.10, 0.088, 0.08), (math.radians(90), 0.0, 0.0), mat_knop),
        # Antena tipis di atas kanan
        add_cylinder("Antena", 0.005, 0.30, (0.13, -0.02, 0.35), (0.0, math.radians(15), 0.0), mat_antena),
    ]

    bpy.ops.object.select_all(action="DESELECT")
    for obj in parts:
        obj.select_set(True)
    bpy.context.view_layer.objects.active = parts[0]
    bpy.ops.object.join()

    radio = bpy.context.active_object
    radio.name = "RadioTua"
    bpy.context.scene.cursor.location = (0.0, 0.0, 0.0)
    bpy.ops.object.origin_set(type="ORIGIN_CURSOR")


def export_glb():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    repo_root = os.path.abspath(os.path.join(script_dir, "..", ".."))
    out_dir = os.path.join(repo_root, "godot_project", "assets", "models", "level2")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "radio_tua.glb")

    bpy.ops.export_scene.gltf(filepath=out_path, export_format="GLB", export_materials="EXPORT")
    print(f"[OK] Berhasil ekspor: {out_path}")


if __name__ == "__main__":
    clear_scene()
    build_radio_tua()
    export_glb()

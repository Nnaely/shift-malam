"""
Aset Python Blender — B-01: panel_tuas (Simple)
Anggota 2: Hasbi Wirya Al Faza (251511012 / ElFazaa)
Game: UNPLUGGED (Level 2 — Lorong Kamar & Ruang Jaga)
"""

import math
import os
import bpy


def clear_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def make_material(name, color, roughness=0.7, metallic=0.3, emission=None, emission_strength=0.0):
    mat = bpy.data.materials.new(name=name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = (*color, 1.0)
    bsdf.inputs["Roughness"].default_value = roughness
    bsdf.inputs["Metallic"].default_value = metallic
    if emission is not None:
        bsdf.inputs["Emission Color"].default_value = (*emission, 1.0)
        bsdf.inputs["Emission Strength"].default_value = emission_strength
    return mat


def add_box(name, size, location, material, rotation=(0.0, 0.0, 0.0)):
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=location, rotation=rotation)
    obj = bpy.context.active_object
    obj.name = name
    obj.scale = size
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    obj.data.materials.append(material)
    return obj


def build_panel_tuas():
    mat_panel = make_material("Panel_Besi", (0.16, 0.17, 0.18), roughness=0.70, metallic=0.75)
    mat_batang = make_material("Batang_Tuas", (0.32, 0.33, 0.35), roughness=0.50, metallic=0.85)
    mat_indikator = make_material("Lampu_Indikator", (0.75, 0.10, 0.10), roughness=0.35, metallic=0.0, emission=(0.8, 0.1, 0.1), emission_strength=1.5)

    mat_merah = make_material("Tuas_Merah", (0.70, 0.14, 0.12), roughness=0.65, metallic=0.1)
    mat_kuning = make_material("Tuas_Kuning", (0.80, 0.62, 0.14), roughness=0.65, metallic=0.1)
    mat_hijau = make_material("Tuas_Hijau", (0.16, 0.55, 0.25), roughness=0.65, metallic=0.1)

    parts = [
        # Kotak panel utama (0.72m x 0.08m x 0.48m, sisi belakang menempel di Y = 0)
        add_box("Kotak_Panel", (0.72, 0.08, 0.48), (0.0, 0.04, 0.24), mat_panel),
        # Lampu indikator di bagian atas tengah panel
        add_box("Lampu_Indikator", (0.10, 0.03, 0.05), (0.0, 0.09, 0.40), mat_indikator),
    ]

    # Tiga tuas sederhana (merah, kuning, hijau) sejajar dengan papan_petunjuk
    tuas_list = [
        ("Tuas_1", -0.20, mat_merah),
        ("Tuas_2", 0.00, mat_kuning),
        ("Tuas_3", 0.20, mat_hijau),
    ]

    for nama, x_pos, mat_pegangan in tuas_list:
        # Batang tuas miring ke depan atas
        parts.append(add_box(f"Batang_{nama}", (0.025, 0.12, 0.025), (x_pos, 0.12, 0.22), mat_batang, rotation=(math.radians(-25), 0.0, 0.0)))
        # Pegangan ujung tuas berwarna
        parts.append(add_box(f"Pegangan_{nama}", (0.09, 0.04, 0.04), (x_pos, 0.175, 0.245), mat_pegangan))

    bpy.ops.object.select_all(action="DESELECT")
    for obj in parts:
        obj.select_set(True)
    bpy.context.view_layer.objects.active = parts[0]
    bpy.ops.object.join()

    panel = bpy.context.active_object
    panel.name = "PanelTuas"
    bpy.context.scene.cursor.location = (0.0, 0.0, 0.0)
    bpy.ops.object.origin_set(type="ORIGIN_CURSOR")


def export_glb():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    repo_root = os.path.abspath(os.path.join(script_dir, "..", ".."))
    out_dir = os.path.join(repo_root, "godot_project", "assets", "models", "level2")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "panel_tuas.glb")

    bpy.ops.export_scene.gltf(filepath=out_path, export_format="GLB", export_materials="EXPORT")
    print(f"[OK] Berhasil ekspor: {out_path}")


if __name__ == "__main__":
    clear_scene()
    build_panel_tuas()
    export_glb()

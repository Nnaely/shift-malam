"""
Aset Python Blender — B-04: papan_petunjuk (Simple)
Anggota 2: Hasbi Wirya Al Faza (251511012 / ElFazaa)
Game: UNPLUGGED (Level 2 — Lorong Kamar & Ruang Jaga)
"""

import os
import bpy


def clear_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def make_material(name, color, roughness=0.8):
    mat = bpy.data.materials.new(name=name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = (*color, 1.0)
    bsdf.inputs["Roughness"].default_value = roughness
    return mat


def add_box(name, size, location, material):
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=location)
    obj = bpy.context.active_object
    obj.name = name
    obj.scale = size
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    obj.data.materials.append(material)
    return obj


def build_papan_petunjuk():
    mat_bingkai = make_material("Bingkai_Kayu", (0.14, 0.08, 0.04), roughness=0.85)
    mat_papan = make_material("Papan_Dasar", (0.22, 0.19, 0.15), roughness=0.90)
    mat_merah = make_material("Kode_1_Merah", (0.70, 0.14, 0.12), roughness=0.7)
    mat_kuning = make_material("Kode_2_Kuning", (0.80, 0.62, 0.14), roughness=0.7)
    mat_hijau = make_material("Kode_3_Hijau", (0.16, 0.55, 0.25), roughness=0.7)

    parts = [
        # Bingkai belakang papan (0.90m x 0.04m x 0.60m)
        add_box("Bingkai", (0.90, 0.04, 0.60), (0.0, 0.02, 0.30), mat_bingkai),
        # Bidang papan bagian dalam
        add_box("Bidang_Papan", (0.80, 0.015, 0.50), (0.0, 0.042, 0.30), mat_papan),
        # Tiga kotak kode urutan tuas (kiri -> tengah -> kanan)
        add_box("Kode_1", (0.18, 0.01, 0.22), (-0.24, 0.052, 0.30), mat_merah),
        add_box("Kode_2", (0.18, 0.01, 0.22), (0.00, 0.052, 0.30), mat_kuning),
        add_box("Kode_3", (0.18, 0.01, 0.22), (0.24, 0.052, 0.30), mat_hijau),
    ]

    bpy.ops.object.select_all(action="DESELECT")
    for obj in parts:
        obj.select_set(True)
    bpy.context.view_layer.objects.active = parts[0]
    bpy.ops.object.join()

    papan = bpy.context.active_object
    papan.name = "PapanPetunjuk"
    bpy.context.scene.cursor.location = (0.0, 0.0, 0.0)
    bpy.ops.object.origin_set(type="ORIGIN_CURSOR")


def export_glb():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    repo_root = os.path.abspath(os.path.join(script_dir, "..", ".."))
    out_dir = os.path.join(repo_root, "godot_project", "assets", "models", "level2")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "papan_petunjuk.glb")

    bpy.ops.export_scene.gltf(filepath=out_path, export_format="GLB", export_materials="EXPORT")
    print(f"[OK] Berhasil ekspor: {out_path}")


if __name__ == "__main__":
    clear_scene()
    build_papan_petunjuk()
    export_glb()

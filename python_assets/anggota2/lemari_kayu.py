"""
Aset Python Blender — B-05: lemari_kayu (Simple)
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


def build_lemari_kayu():
    mat_kayu = make_material("Kayu", (0.20, 0.11, 0.06), roughness=0.85)
    mat_pintu = make_material("Kayu_Pintu", (0.15, 0.08, 0.04), roughness=0.85)
    mat_pegangan = make_material("Pegangan", (0.30, 0.28, 0.25), roughness=0.6)

    parts = [
        # Badan utama lemari (0.90m x 0.45m x 1.85m)
        add_box("Badan", (0.90, 0.45, 1.85), (0.0, 0.0, 0.925), mat_kayu),
        # Dua pintu depan
        add_box("Pintu_Kiri", (0.42, 0.02, 1.75), (-0.22, 0.235, 0.925), mat_pintu),
        add_box("Pintu_Kanan", (0.42, 0.02, 1.75), (0.22, 0.235, 0.925), mat_pintu),
        # Dua pegangan sederhana
        add_box("Pegangan_Kiri", (0.025, 0.03, 0.12), (-0.05, 0.26, 0.95), mat_pegangan),
        add_box("Pegangan_Kanan", (0.025, 0.03, 0.12), (0.05, 0.26, 0.95), mat_pegangan),
    ]

    bpy.ops.object.select_all(action="DESELECT")
    for obj in parts:
        obj.select_set(True)
    bpy.context.view_layer.objects.active = parts[0]
    bpy.ops.object.join()

    lemari = bpy.context.active_object
    lemari.name = "LemariKayu"
    bpy.context.scene.cursor.location = (0.0, 0.0, 0.0)
    bpy.ops.object.origin_set(type="ORIGIN_CURSOR")


def export_glb():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    repo_root = os.path.abspath(os.path.join(script_dir, "..", ".."))
    out_dir = os.path.join(repo_root, "godot_project", "assets", "models", "level2")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "lemari_kayu.glb")

    bpy.ops.export_scene.gltf(filepath=out_path, export_format="GLB", export_materials="EXPORT")
    print(f"[OK] Berhasil ekspor: {out_path}")


if __name__ == "__main__":
    clear_scene()
    build_lemari_kayu()
    export_glb()

"""
Aset Python Blender — B-02: pintu_besi (Simple)
Anggota 2: Hasbi Wirya Al Faza (251511012 / ElFazaa)
Game: UNPLUGGED (Level 2 — Lorong Kamar & Ruang Jaga)
"""

import os
import bpy


def clear_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def make_material(name, color, roughness=0.65, metallic=0.7):
    mat = bpy.data.materials.new(name=name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = (*color, 1.0)
    bsdf.inputs["Roughness"].default_value = roughness
    bsdf.inputs["Metallic"].default_value = metallic
    return mat


def add_box(name, size, location, material):
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=location)
    obj = bpy.context.active_object
    obj.name = name
    obj.scale = size
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    obj.data.materials.append(material)
    return obj


def build_pintu_besi():
    mat_kusen = make_material("Kusen_Besi", (0.14, 0.15, 0.16), roughness=0.70, metallic=0.80)
    mat_daun = make_material("Daun_Besi", (0.22, 0.24, 0.25), roughness=0.65, metallic=0.75)
    mat_kaca = make_material("Kaca_Gelap", (0.08, 0.12, 0.14), roughness=0.25, metallic=0.10)
    mat_gagang = make_material("Gagang_Besi", (0.35, 0.35, 0.36), roughness=0.45, metallic=0.85)

    parts = [
        # Kusen pintu (lebar total 1.10m, tinggi 2.20m)
        add_box("Kusen_Kiri", (0.08, 0.12, 2.20), (-0.51, 0.0, 1.10), mat_kusen),
        add_box("Kusen_Kanan", (0.08, 0.12, 2.20), (0.51, 0.0, 1.10), mat_kusen),
        add_box("Kusen_Atas", (1.10, 0.12, 0.08), (0.0, 0.0, 2.16), mat_kusen),
        # Daun pintu besi (0.94m x 0.06m x 2.12m)
        add_box("Daun_Pintu", (0.94, 0.06, 2.12), (0.0, 0.0, 1.06), mat_daun),
        # Jendela kecil di bagian atas pintu
        add_box("Jendela_Atas", (0.36, 0.07, 0.30), (0.0, 0.0, 1.68), mat_kaca),
        # Gagang pintu depan & belakang
        add_box("Gagang_Depan", (0.12, 0.04, 0.03), (0.34, 0.05, 1.02), mat_gagang),
        add_box("Gagang_Belakang", (0.12, 0.04, 0.03), (0.34, -0.05, 1.02), mat_gagang),
    ]

    bpy.ops.object.select_all(action="DESELECT")
    for obj in parts:
        obj.select_set(True)
    bpy.context.view_layer.objects.active = parts[0]
    bpy.ops.object.join()

    pintu = bpy.context.active_object
    pintu.name = "PintuBesi"
    bpy.context.scene.cursor.location = (0.0, 0.0, 0.0)
    bpy.ops.object.origin_set(type="ORIGIN_CURSOR")


def export_glb():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    repo_root = os.path.abspath(os.path.join(script_dir, "..", ".."))
    out_dir = os.path.join(repo_root, "godot_project", "assets", "models", "level2")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "pintu_besi.glb")

    bpy.ops.export_scene.gltf(filepath=out_path, export_format="GLB", export_materials="EXPORT")
    print(f"[OK] Berhasil ekspor: {out_path}")


if __name__ == "__main__":
    clear_scene()
    build_pintu_besi()
    export_glb()

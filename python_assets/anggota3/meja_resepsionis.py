"""UNPLUGGED | Level 3 - Meja resepsionis (C-01).
Buka di Blender > Scripting > Open, lalu tekan Alt+P.
Skala 1 unit = 1 meter. Sisi pengunjung menghadap -Y.
"""

from pathlib import Path
from math import radians

import bpy


NAMA = "Meja_Resepsionis"
LEBAR = 2.80
KEDALAMAN = 0.92
TINGGI = 1.12


def lokasi_ekspor():
    """Di repo, kirim GLB ke Level 3. Salinan lepas memakai folder skrip."""
    editor = bpy.context.space_data
    teks = getattr(editor, "text", None)
    if teks and teks.filepath:
        sumber = Path(bpy.path.abspath(teks.filepath))
    elif bpy.data.filepath and teks:
        sumber = Path(bpy.data.filepath)
    else:
        sumber = Path(__file__)
    folder = sumber.resolve().parent
    if folder.name == "anggota3" and folder.parent.name == "python_assets":
        folder = folder.parent.parent / "godot_project/assets/models/level3"
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "meja_resepsionis.glb"


def material(nama, warna, logam=0.0, kasar=0.55):
    """Warna viewport dan material ekspor memakai nilai yang sama."""
    nama = "C01 - " + nama
    mat = bpy.data.materials.get(nama) or bpy.data.materials.new(nama)
    if mat.node_tree is None:
        mat.use_nodes = True
    shader = mat.node_tree.nodes.get("Principled BSDF")
    mat.diffuse_color = (*warna, 1.0)
    shader.inputs["Base Color"].default_value = mat.diffuse_color
    shader.inputs["Metallic"].default_value = logam
    shader.inputs["Roughness"].default_value = kasar
    return mat


def balok(nama, ukuran, posisi, bahan, bevel=0.004):
    """Bentuk satu papan dengan tepi sedikit membulat."""
    bpy.ops.mesh.primitive_cube_add(size=1, location=posisi)
    objek = bpy.context.object
    objek.name = nama
    objek.dimensions = ukuran
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    objek.data.materials.append(bahan)
    if bevel:
        tepi = objek.modifiers.new("Tepi", "BEVEL")
        tepi.width = min(bevel, min(ukuran) / 3)
        tepi.segments = 2
        bpy.ops.object.modifier_apply(modifier=tepi.name)
    return objek


def papan_nama():
    """Tulisan timbul menghadap pengunjung, dikonversi ke mesh untuk GLB."""
    bpy.ops.object.text_add(location=(0, -0.435, 0.59), rotation=(radians(90), 0, 0))
    huruf = bpy.context.object
    huruf.data.body = "RESEPSIONIS"
    huruf.data.align_x = "CENTER"
    huruf.data.align_y = "CENTER"
    huruf.data.space_character = 1.18
    huruf.data.size = 0.156
    huruf.data.extrude = 0.002
    huruf.data.resolution_u = 4
    huruf.data.materials.append(emas)
    bpy.ops.object.convert(target="MESH")


def buat_meja():
    # Alas, badan depan, dan dua tingkat permukaan meja.
    balok("Alas", (2.56, 0.74, 0.12), (0, 0, 0.06), gelap, 0.012)
    balok("Lis bawah", (2.68, 0.83, 0.06), (0, 0, 0.15), kayu, 0.01)
    balok("Garis bawah", (2.66, 0.82, 0.012), (0, 0, 0.185), kuningan)
    balok("Badan depan", (2.62, 0.08, 0.84), (0, -0.35, 0.60), gelap)
    balok("Meja kerja", (2.54, 0.70, 0.045), (0, 0.04, 0.75), kayu)
    balok("Ambang", (2.68, 0.84, 0.065), (0, 0, 1.01), kayu, 0.01)
    balok("Lis atas", (2.73, 0.86, 0.016), (0, 0, 1.047), kuningan)
    balok("Daun meja", (LEBAR, KEDALAMAN, 0.065),
          (0, 0, TINGGI - 0.0325), batu, 0.014)

    # Panel depan hijau dengan bingkai kayu dan tulisan kuningan.
    balok("Panel hijau", (1.48, 0.034, 0.73), (0, -0.403, 0.58), hijau)
    for z in (0.231, 0.929):
        balok("Bingkai mendatar", (1.48, 0.017, 0.018), (0, -0.423, z), kuningan)
    for z in (0.444, 0.736):
        balok("Garis hias", (0.98, 0.012, 0.009), (0, -0.423, z), emas)
        ornamen = balok("Wajik", (0.058, 0.014, 0.058), (0, -0.432, z), emas)
        ornamen.rotation_euler.y = radians(45)
    papan_nama()

    # Nilai -1 dan 1 mencerminkan bagian kiri dan kanan.
    for sisi in (-1, 1):
        x = sisi * 1.27
        balok("Dinding", (0.08, 0.78, 0.8), (x, 0, 0.58), kayu)
        balok("Panel samping", (0.02, 0.63, 0.65), (sisi * 1.318, 0, 0.58), gelap)
        for y in (-0.33, 0.33):
            balok("Lis samping", (0.024, 0.016, 0.68), (sisi * 1.32, y, 0.58), kuningan)
        for z in (0.24, 0.92):
            balok("Lis samping", (0.024, 0.676, 0.016), (sisi * 1.32, 0, z), kuningan)

        balok("Bingkai tegak", (0.018, 0.017, 0.68), (sisi * 0.73, -0.423, 0.58), kuningan)
        for i in range(6):
            posisi = (sisi * (0.805 + i * 0.09), -0.407, 0.58)
            balok("Bilah kayu", (0.078, 0.053, 0.77), posisi, kayu, 0.008)

        # Laci dan pegangan pada sisi petugas.
        x_laci = sisi * 0.97
        balok("Kabinet", (0.52, 0.64, 0.54), (x_laci, 0.025, 0.455), gelap)
        for z in (0.28, 0.46, 0.64):
            balok("Laci", (0.49, 0.03, 0.16), (x_laci, 0.36, z), kayu)
            balok("Pegangan", (0.16, 0.03, 0.021), (x_laci, 0.39, z), kuningan)


def gabungkan(bagian):
    """Satu objek dengan titik asal di tengah lantai, terpisah dari objek lain."""
    bpy.ops.object.select_all(action="DESELECT")
    for objek in bagian:
        objek.select_set(True)
    bpy.context.view_layer.objects.active = bagian[0]
    bpy.ops.object.join()
    meja = bpy.context.object
    meja.name = NAMA
    meja.data.name = NAMA
    meja.data.transform(meja.matrix_world.copy())
    meja.matrix_world.identity()
    return meja


def jalankan():
    if bpy.context.mode != "OBJECT":
        raise RuntimeError("Pilih Object Mode sebelum menjalankan skrip.")
    tujuan = lokasi_ekspor()
    # Hanya perbarui meja hasil skrip ini saat dijalankan ulang.
    for objek in list(bpy.context.scene.objects):
        if objek.get("aset_unplugged") == "C-01":
            mesh = objek.data
            bpy.data.objects.remove(objek, do_unlink=True)
            if mesh.users == 0:
                bpy.data.meshes.remove(mesh)

    sebelum = set(bpy.context.scene.objects)
    buat_meja()
    bagian = [obj for obj in bpy.context.scene.objects if obj not in sebelum]
    meja = gabungkan(bagian)
    meja["aset_unplugged"] = "C-01"
    bpy.ops.export_scene.gltf(filepath=str(tujuan), export_format="GLB",
                              use_selection=True, export_yup=True)
    print("Hasil ekspor:", tujuan)


kayu = material("Kayu walnut", (0.31, 0.105, 0.045))
gelap = material("Kayu gelap", (0.092, 0.034, 0.021))
hijau = material("Hijau botol", (0.018, 0.112, 0.095))
batu = material("Batu arang", (0.052, 0.064, 0.072), kasar=0.3)
kuningan = material("Lis kuningan", (0.72, 0.39, 0.115), logam=0.65)
emas = material("Huruf emas", (0.98, 0.72, 0.32), logam=0.45)
jalankan()

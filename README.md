# SHIFT MALAM

Simple Atmospheric Horror. Tugas Besar 3D Praktikum Komputer Grafik 25IF2115, Politeknik Negeri Bandung.

Pemain berperan sebagai penjaga malam di gedung tua 3 lantai yang mati lampu total saat badai. Seluruh pintu keluar terkunci. Pemain menyusuri 3 zona indoor, menyelesaikan teka-teki sederhana, lalu keluar lewat lobi utama.

## Engine

- Godot 4.7.2-stable Mono (.NET, C#, GL Compatibility)
- First-person 3D indoor, interaksi RayCast3D tombol E
- Durasi tamat sekitar 3-5 menit

## Level

1. Ruang Arsip dan Gudang Bawah, cari 3 sekring dan pasang ke kotak sekring
2. Lorong Kamar dan Ruang Jaga, amati kode papan petunjuk dan radio, tarik 3 tuas urutan benar
3. Lobi Utama dan Pintu Keluar, nyalakan lentera darurat, aktifkan tombol buka kunci, keluar pintu utama

## Pembagian kerja

Tim 3 mahasiswa. Setiap anggota mengerjakan 1 level, 5 aset Python Blender, dan 1 sistem bersama. Rincian ada di GDD.

- Anggota 1: Level 1, Player Controller dan kamera FPS
- Anggota 2: Level 2, sistem interaksi dan HUD
- Anggota 3: Level 3, sistem audio, menu UI, integrasi level

Nama, NIM, dan akun GitHub tiap anggota diisi masing-masing. Setiap anggota commit memakai akun GitHub sendiri.

## Aturan aset

- Setiap anggota membuat minimal 5 aset 3D dengan skrip Python Blender, diekspor ke .glb. Total tim 15 aset.
- Aset eksternal maksimal 45, wajib dicatat pembuat, sumber URL, lisensi, dan perubahannya di GDD.
- Skala 1 unit Blender = 1 meter, origin di bawah tengah objek.

## Kontrak teknis

Semua objek interaktif mengimplementasikan interface IInteractable. Lantai diberi group surface_wood, surface_stone, atau surface_metal untuk suara langkah.

## Cara kerja tim

- Branch masing-masing: dev-level1, dev-level2, dev-level3
- Jangan mengedit file .tscn milik anggota lain
- Pesan commit deskriptif, contoh feat(level2): tambah skrip panel_tuas.py

## Tenggat

- GDD: 16 Desember 2026
- Game final dan berkas UAS: 2 Januari 2027 pukul 20.00 WIB

# Brief Proyek Tugas Besar 3D — *SHIFT MALAM* (Simple Atmospheric Horror)

> **Tujuan Dokumen Ini:** Panduan lengkap (konteks, aturan resmi, konsep game, pembagian tugas 3 orang, dan kontrak teknis) agar seluruh anggota tim **dan AI assistant masing-masing anggota** memiliki pemahaman yang sama persis, tidak saling bentrok saat coding/GitHub, dan memenuhi 100% syarat penilaian UAS Praktikum Komputer Grafik (25IF2115 — Politeknik Negeri Bandung).

---

## 1. Informasi & Aturan Wajib Tugas Besar

- **Engine & Bahasa:** **Godot 4.7.2-stable (Mono / .NET, C#, Renderer: GL Compatibility)**  
  *(Wajib seragam di ketiga laptop agar file `.tscn` tidak konflik).*
- **Sudut Pandang:** **First-Person 3D** (sesuai starter Jobsheet 1–4; deteksi interaksi menggunakan `RayCast3D` dari kamera).
- **Lingkungan:** **Stage utama wajib Indoor (dalam ruangan)** untuk semua level.
- **Jumlah Tim & Level:** **3 Mahasiswa = 3 Level Indoor** (1 orang bertanggung jawab penuh pada 1 level + 1 sistem bersama).
- **Aturan Aset Python Blender (KRUSIAL):**
  - Setiap mahasiswa **wajib membuat tepat minimal 5 aset 3D menggunakan skrip Python (`.py`) di Blender** dan mengekspornya ke `.glb`.
  - Total aset Python tim = **15 aset** (5 + 5 + 5). Tidak boleh timpang antaranggota.
  - Aset eksternal (audio CC0, tekstur, prop tambahan) maksimal `3 × 15 = 45` aset, dan **wajib dicatat pembuat, sumber URL, lisensi, serta perubahannya**. Plagiarisme = nilai **0**.
- **Aturan GitHub (Wajib untuk Tim):**
  - 1 repositori GitHub bersama sejak penyusunan GDD (boleh Private, **wajib undang akun GitHub dosen**).
  - Setiap anggota wajib *commit* menggunakan **akun GitHub masing-masing** dengan pesan commit yang jelas.
- **Deadline:**
  - **GDD (Tugas 1):** 16 Desember 2026
  - **Game Final & Berkas UAS:** 2 Januari 2027 pukul 20.00 WIB
- **Bobot Penilaian:** 60% Estetika & Gameplay (visual, lighting, UX, audio, keseruan) + 40% Kesesuaian README & Video Demo.

---

## 2. Konsep Game: *SHIFT MALAM* (Simple Atmospheric Horror)

### Premis Singkat
Pemain berperan sebagai **penjaga malam** di sebuah gedung tua berlantai 3 yang tiba-tiba mengalami mati lampu total saat badai malam, dan seluruh pintu keluar otomatis terkunci. Untuk bisa keluar, pemain harus menyusuri 3 zona indoor dari lantai atas/bawah hingga lobi utama sambil menyelesaikan teka-teki sederhana di tengah suasana gelap dan mencekam.

### Kenapa *Simple Atmospheric Horror*?
- **Tanpa AI monster pengejar yang rumit** (hemat waktu, minim bug, tidak perlu animasi karakter kompleks).
- **Rasa horor dibangun dari atmosfer:**
  - Ruangan gelap dengan **senter pemain** (`F`) dan lampu plafon yang berkedip (*flicker*).
  - **Audio spasial 3D** (suara hujan/angin di luar, detak jam dinding, dengung listrik, radio statis dari balik kamar, suara pintu berderit).
  - **Umpan balik visual kontras:** saat teka-teki lantai selesai, lampu ruangan menyala / lampu indikator berubah hijau dan pintu terbuka.
- **Durasi ideal:** ~3–5 menit untuk menamatkan 3 level (pas untuk video demo maksimal 10 menit).

### Alur Inti (*Core Loop*)
1. **Eksplorasi** ruangan indoor gelap berbekal senter, penunjuk arah, dan petunjuk suara.
2. **Temukan & amati** item/petunjuk (sekring, papan kode, sumber suara radio, lentera).
3. **Interaksi (`E`)** lewat `RayCast3D` kamera saat teks petunjuk muncul di layar.
4. **Umpan balik** (cahaya berubah, suara efek diputar, status objektif diperbarui) → **Pintu terbuka** → Lanjut ke level berikutnya hingga keluar di Level 3.

### Alur Layar (*Screen Flow*)
`Main Menu (Mulai / Keluar)` → `Level 1` → `Level 2` → `Level 3` → `Layar Selesai (Main Lagi / Menu Utama)`  
*(Di semua level, tombol `Esc` membuka **Pause Menu**: Lanjutkan / Ulangi Level / Menu Utama).*

---

## 3. Penerapan 5 Modul Praktikum (Wajib Ada di Game)

1. **Modul 1 — Lingkungan 3D:** 3 stage indoor terhubung, permainan cahaya gelap-terang, *leading lines* / papan penunjuk arah, dan uji jarak pandang dari ambang pintu.
2. **Modul 2 — Gerak & Kamera:** Kontrol FPS (`W/A/S/D` jalan, `Shift` lari, `Space` lompat, Mouse untuk menoleh dengan batas menengadah, `F` senter) + collision batas ruangan.
3. **Modul 3 — Petunjuk & Interaksi:** `RayCast3D` dari kamera mendeteksi objek interaktif dalam jarak tertentu → muncul teks HUD (mis. `"Tekan E untuk mengambil sekring"` / `"Tekan E untuk menyalakan lentera"`) → tekan `E` mengubah status visual & logika objek.
4. **Modul 4 — Audio:**
   - **Suara latar (ambient):** hujan/angin & dengung ruangan gelap.
   - **Suara langkah pada 3 permukaan berbeda:** `Kayu` (lantai/papan), `Batu/Keramik` (koridor/lobi), `Besi/Karpet` (ruang mesin/jaga).
   - **Efek suara interaksi & informasi audio:** klik saklar, generator hidup, suara radio statis & detak jam yang memandu pemain menemukan objek tujuan.
5. **Modul 5 — Penyempurnaan & Uji Main:** Playtest tanpa arahan dari menu sampai tamat, catat lokasi pemain tersesat, perbaiki cahaya/penanda arah, lalu uji ulang (didokumentasikan di GDD).

---

## 4. Pembagian Jobdesk & 15 Aset Python (3 Orang × 5 Aset)

Setiap anggota memegang **1 Level penuh**, **5 Aset Python Blender**, dan **1 Sistem Bersama**.

---

### Anggota 1 — `[Isi Nama / NIM / GitHub]`
- **Level yang Dikerjakan:** **Level 1 (`scenes/level_1.tscn`) — Ruang Arsip & Gudang Bawah**
  - *Suasana:* Gelap, rak-rak arsip sempit membentuk lorong, lampu plafon berkedip merah/putih, lantai beton & papan kayu.
  - *Tujuan Pemain:* Mencari **3 sekring** yang tersebar di area rak/meja, lalu memasangnya ke **kotak sekring**.
  - *Syarat Lanjut:* Setelah 3 sekring terpasang, lampu lorong menyala terang, suara listrik hidup terdengar, dan pintu menuju Level 2 terbuka.
- **Tanggung Jawab Sistem Bersama:** **Player Controller & Kamera FPS** (`scripts/PlayerController.cs`)
  - Gerak `WASD`, lari `Shift`, lompat `Space`, rotasi kamera mouse + batas pitch (`-80°` s.d. `80°`), toggle senter `F`, serta deteksi grup permukaan lantai untuk suara langkah.
- **5 Aset Python Blender (`python_assets/anggota1/` → `godot_project/assets/models/level1/`):**
  1. `rak_arsip.py` → `rak_arsip.glb` *(rak penyimpanan pembentuk lorong ruang arsip)*
  2. `kotak_sekring.py` → `kotak_sekring.glb` *(panel listrik tempat memasang sekring)*
  3. `sekring.py` → `sekring.glb` *(item interaktif yang diambil pemain)*
  4. `lampu_plafon.py` → `lampu_plafon.glb` *(lampu gantung yang berkedip di koridor)*
  5. `meja_arsip.py` → `meja_arsip.glb` *(meja kayu tua tempat meletakkan sekring/catatan)*

---

### Anggota 2 — `[Isi Nama / NIM / GitHub]`
- **Level yang Dikerjakan:** **Level 2 (`scenes/level_2.tscn`) — Lorong Kamar & Ruang Jaga**
  - *Suasana:* Lorong panjang remang dengan 3 ruangan samping, suara **radio tua** statis terdengar dari salah satu kamar sebagai petunjuk arah, lantai keramik & karpet ruang jaga.
  - *Tujuan Pemain:* Mengamati kode urutan pada **papan petunjuk** dan menemukan sumber suara radio, lalu menarik **3 tuas pada panel saklar** dengan urutan yang benar.
  - *Syarat Lanjut:* Jika urutan salah terdengar bunyi *buzz* error; jika benar indikator berubah hijau dan **pintu besi** menuju Level 3 terbuka.
- **Tanggung Jawab Sistem Bersama:** **Sistem Interaksi (`RayCast3D`) & HUD** (`scripts/InteractionSystem.cs`, `scripts/IInteractable.cs`, `scenes/ui/hud.tscn`)
  - Crosshair tengah layar, prompt teks dinamis (`"Tekan E untuk ..."`), teks objektif aktif di pojok layar, dan notifikasi singkat saat interaksi berhasil/gagal.
- **5 Aset Python Blender (`python_assets/anggota2/` → `godot_project/assets/models/level2/`):**
  1. `panel_tuas.py` → `panel_tuas.glb` *(panel saklar/tuas puzzle urutan)*
  2. `pintu_besi.py` → `pintu_besi.glb` *(pintu terkunci pembatas ke Level 3)*
  3. `radio_tua.py` → `radio_tua.glb` *(properti ruang jaga & sumber audio petunjuk)*
  4. `papan_petunjuk.py` → `papan_petunjuk.glb` *(papan dinding berisi kode urutan & arah)*
  5. `lemari_kayu.py` → `lemari_kayu.glb` *(furnitur pengisi kamar & lorong)*

---

### Anggota 3 — `[Isi Nama / NIM / GitHub]`
- **Level yang Dikerjakan:** **Level 3 (`scenes/level_3.tscn`) — Lobi Utama & Pintu Keluar**
  - *Suasana:* Lobi luas tapi gelap total, suara hujan badai dari luar dan detak **jam dinding** yang keras, lantai batu/marmer & karpet lobi.
  - *Tujuan Pemain:* Menyalakan **lentera darurat** (interaksi on/off yang mengubah teks prompt & cahaya), mengikuti suara detak/alarm ke **meja resepsionis** untuk mengaktifkan tombol buka kunci utama, lalu keluar lewat **pintu utama**.
  - *Syarat Selesai:* Saat pemain berinteraksi dengan **pintu utama** yang sudah terbuka, muncul **Layar Selesai** dengan opsi *Main Lagi*.
- **Tanggung Jawab Sistem Bersama:** **Sistem Audio (Modul 4), Menu UI, & Integrasi Level** (`scripts/AudioManager.cs`, `scripts/LevelManager.cs`, `scenes/ui/main_menu.tscn`, `scenes/ui/pause_menu.tscn`, `scenes/ui/ending_screen.tscn`)
  - Suara latar (ambient), suara langkah 3 permukaan (kayu, batu, besi/karpet), SFX interaksi, alur perpindahan scene antar-level, dan penggabungan akhir proyek.
- **5 Aset Python Blender (`python_assets/anggota3/` → `godot_project/assets/models/level3/`):**
  1. `meja_resepsionis.py` → `meja_resepsionis.glb` *(pusat lobi & lokasi tombol buka kunci)*
  2. `lentera_darurat.py` → `lentera_darurat.glb` *(objek interaksi nyalakan/padamkan lampu)*
  3. `jam_dinding.py` → `jam_dinding.glb` *(properti lobi & sumber audio detak)*
  4. `kursi_tunggu.py` → `kursi_tunggu.glb` *(furnitur ruang tunggu & pembentuk jalur)*
  5. `pintu_utama.py` → `pintu_utama.glb` *(pintu keluar / pemicu layar menang)*

---

## 5. Struktur Folder Repositori GitHub

```text
shift-malam-3d/
├── .gitignore
├── README.md
├── docs/
│   ├── GDD_ShiftMalam.docx
│   └── BRIEF_PROYEK_TUBES_3D.md
├── python_assets/
│   ├── anggota1/           # 5 file .py (rak_arsip.py, kotak_sekring.py, dll.)
│   ├── anggota2/           # 5 file .py (panel_tuas.py, pintu_besi.py, dll.)
│   └── anggota3/           # 5 file .py (meja_resepsionis.py, lentera_darurat.py, dll.)
└── godot_project/          # Folder proyek Godot 4.7.2 Mono
    ├── project.godot
    ├── assets/
    │   ├── models/
    │   │   ├── level1/     # .glb hasil ekspor Anggota 1
    │   │   ├── level2/     # .glb hasil ekspor Anggota 2
    │   │   └── level3/     # .glb hasil ekspor Anggota 3
    │   ├── audio/          # ambient, footsteps (kayu/batu/besi), sfx
    │   └── textures/       # tekstur eksternal (catat sumber & lisensi!)
    ├── scenes/
    │   ├── player/
    │   │   └── player.tscn
    │   ├── ui/
    │   │   ├── main_menu.tscn
    │   │   ├── hud.tscn
    │   │   ├── pause_menu.tscn
    │   │   └── ending_screen.tscn
    │   ├── level_1.tscn    # Milik Anggota 1
    │   ├── level_2.tscn    # Milik Anggota 2
    │   └── level_3.tscn    # Milik Anggota 3
    └── scripts/
        ├── core/
        │   ├── IInteractable.cs
        │   ├── LevelManager.cs
        │   └── AudioManager.cs
        ├── player/
        │   ├── PlayerController.cs
        │   └── InteractionSystem.cs
        └── levels/
            ├── Level1Controller.cs
            ├── Level2Controller.cs
            └── Level3Controller.cs
```

---

## 6. Kontrak Teknis (Agar Kode & Aset 3 Orang Langsung Nyambung)

### A. Standar Aset Blender Python
- **Skala:** `1 unit Blender = 1 meter` (tinggi mata player ~`1.6 m`, tinggi pintu ~`2.2 m`, tinggi plafon ruangan ~`3.0 - 3.5 m`).
- **Pivot/Origin:** Letakkan origin objek di bagian bawah tengah (`Z = 0`) agar mudah ditaruh di lantai Godot.
- **Material:** Beri material dasar (Principled BSDF warna/roughness/metallic/emission) langsung di skrip Python agar saat diekspor ke `.glb` sudah terlihat rapi tanpa tekstur berat.
- **Format Ekspor:** Selalu ekspor ke `.glb` dengan `bpy.ops.export_scene.gltf(filepath=..., export_format='GLB')`.

### B. Standar Interface Interaksi C# di Godot
Semua objek yang bisa ditekan `E` di Level 1, 2, dan 3 **wajib mengimplementasikan interface yang sama**:
```csharp
public interface IInteractable
{
    string GetPromptText();          // Contoh: "Tekan E untuk mengambil sekring"
    void Interact(Node3D interactor); // Aksi saat pemain menekan E
}
```

### C. Standar Deteksi Permukaan Lantai (Audio Langkah — Modul 4)
Setiap `StaticBody3D` lantai di Level 1, 2, dan 3 wajib diberi **Node Group** sesuai bahannya agar script langkah kaki otomatis memutar suara yang benar:
- `surface_wood` (kayu)
- `surface_stone` (batu / beton / keramik)
- `surface_metal` (besi / karpet / plat)

### D. Aturan Git Biar Tidak Konflik
1. Jangan mengedit file `.tscn` milik anggota lain.
2. Kerjakan di branch masing-masing: `dev-level1`, `dev-level2`, `dev-level3`.
3. Wajib pakai `.gitignore` yang mengecualikan `.godot/`, `.mono/`, `bin/`, `obj/`, `.vs/`, `*.blend1`.
4. Setiap commit wajib dari akun GitHub masing-masing dengan pesan deskriptif (contoh: `feat(level2): tambah skrip panel_tuas.py dan puzzle urutan saklar`).

---

## 7. Panduan Cara Pakai File Ini untuk AI Teman Satu Tim

Kirim file `BRIEF_PROYEK_TUBES_3D.md` ini ke AI masing-masing anggota, lalu beri prompt singkat seperti ini:

> *"Baca file `BRIEF_PROYEK_TUBES_3D.md`. Saya adalah **Anggota [1 / 2 / 3]**. Tolong ikuti seluruh aturan engine (Godot 4.7.2 Mono C#), struktur folder, kontrak `IInteractable`, standar group permukaan lantai, dan fokus bantu saya mengerjakan **5 skrip aset Python Blender**, **Level [1 / 2 / 3]**, serta **sistem bersama bagian saya** tanpa mengubah file milik anggota lain."*

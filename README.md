# render

Render animasi lewat GitHub Actions (repo publik: 4 core, 16 GB RAM, gratis dan tak terbatas).

## B6 Render (Studio 62)

Workflow `.github/workflows/b6-render.yml` menjalankan mesin B6 dari
[doorlessai/stickman-video-director](https://github.com/doorlessai/stickman-video-director)
(lisensi MIT, dikunci ke commit `a51dfdf`). Mesin itu tidak disalin ke repo ini; hanya folder
`assets/b6/studio` yang diambil saat workflow jalan, dan pustaka native dibangun dari kode sumber.

### Cara pakai
1. Buka tab **Actions** -> **B6 Render** -> **Run workflow**.
2. Pertama pilih `mode = doctor` (cek apakah GPU software/WebGPU dan pustaka jalan).
3. Bila doctor lolos: `preflight` (cek data), `preview` (540p), lalu `render` (1080p).
4. Unduh video dari **Artifacts** di halaman run.

### Format proyek
Satu folder (contoh `projects/contoh`) berisi `project.json` (`renderer: b6-studio-62`, `ratio`, `duration`),
`shots.json`, `captions.json`, dan `mix.wav` (suara campuran; dibuat senyap otomatis bila tidak ada).
Semuanya data JSON, tanpa skrip.

### Status jujur
- `preflight` untuk proyek contoh sudah dicek di luar GitHub (180 frame, 3 adegan, valid).
- **Doctor, preview, dan render di Actions BELUM pernah dijalankan.** Dokumen B6 hanya menyatakan dites
  di Apple Silicon. Runner GitHub tidak punya GPU; workflow memakai driver Vulkan software (lavapipe),
  dan belum diketahui apakah `wgpu` mau memakainya. Bila `doctor` gagal, baca lognya dan kirim ke asisten.
- Render software pada 1080p bisa lambat; mulai dengan `preview`.

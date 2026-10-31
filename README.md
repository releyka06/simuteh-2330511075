# SIMUTEH - Praktikum Computer Vision

Repository ini berisi dokumentasi dan hasil pengerjaan praktikum mata kuliah Computer Vision.

## Daftar Praktikum

### B1 - Lingkungan
Pengenalan lingkungan kerja, instalasi dan pemeriksaan library, serta persiapan dataset untuk praktikum Computer Vision.

### B2 - Citra Warna
Praktikum pengolahan citra warna menggunakan OpenCV dan NumPy, termasuk analisis serta manipulasi citra.

### B3 - Histogram
Praktikum analisis histogram citra, contrast stretching, histogram equalization, gamma correction, dan CLAHE.

## Struktur Repository

```text
simuteh-2330511075/
├── data/
├── notebook/
│   ├── B1_lingkungan.ipynb
│   ├── B2_citra_warna.ipynb
│   └── B3_histogram.ipynb
├── src/
│   ├── utils_cv.py
│   └── buat_dataset_sintetis.py
├── hasil/
├── laporan/
├── README.md
├── requirements.txt
└── .gitignore


## B5 - Praproses Citra

### Tujuan
Tahap ini melakukan praproses citra daun untuk meningkatkan kualitas citra,
mengurangi noise, dan membantu memperjelas perbedaan area daun sehat dan bercak.

### Parameter Praproses

| Parameter | Nilai |
|---|---:|
| Lebar citra | 640 |
| Gamma | 1.0 |
| CLAHE Clip Limit | 2.0 |
| CLAHE Tile Grid | 8 |
| Filter | Median |
| Kernel | 3 |
| Sigma | 1.0 |
| Ketajaman | 0.0 |

Parameter disimpan pada `hasil/param_praproses.json`.

### Tahapan Pipeline
1. Resize citra menjadi lebar 640 piksel.
2. Koreksi gamma.
3. Peningkatan kontras lokal menggunakan CLAHE.
4. Pengurangan noise menggunakan median filtering.
5. Penajaman citra (dinonaktifkan dengan tajam_k = 0.0).

### Hasil Pengujian
- Pengujian kontras bercak dilakukan pada 40 citra berbercak.
- Pengujian variasi intensitas dilakukan pada 20 citra sehat.
- Rata-rata perubahan standar deviasi citra sehat: -10.864%.
- Kontras bercak meningkat pada 9 dari 10 kombinasi kelas dan kondisi pencahayaan.

### File Hasil
- `hasil/param_praproses.json`
- `hasil/b5_hasil_kb_40_citra.csv`
- `hasil/b5_tabel12_perbandingan_kb.csv`
- `hasil/b5_hasil_sehat_20_citra.csv`
- `hasil/b5_ringkasan_sehat.csv`
- `hasil/b5_panel_citra_sehat.png`
- `hasil/b5_diagram_alur_praproses.png`

### Reproducibility
1. Clone repository.
2. Buka notebook B5 di Google Colab.
3. Pastikan dataset tersedia di folder `data/sintetis/`.
4. Jalankan seluruh cell notebook dari awal sampai akhir.
5. Gunakan parameter yang tersimpan pada `hasil/param_praproses.json`.

Dataset sintetis dibuat menggunakan seed 1075 agar proses pembangkitan data dapat direproduksi.


## B5 - Praproses Citra

### Tujuan
Tahap ini melakukan praproses citra daun untuk meningkatkan kualitas citra,
mengurangi noise, dan membantu memperjelas perbedaan area daun sehat dan bercak.

### Parameter Praproses

| Parameter | Nilai |
|---|---:|
| Lebar citra | 640 |
| Gamma | 1.0 |
| CLAHE Clip Limit | 2.0 |
| CLAHE Tile Grid | 8 |
| Filter | Median |
| Kernel | 3 |
| Sigma | 1.0 |
| Ketajaman | 0.0 |

Parameter disimpan pada `hasil/param_praproses.json`.

### Tahapan Pipeline
1. Resize citra menjadi lebar 640 piksel.
2. Koreksi gamma.
3. Peningkatan kontras lokal menggunakan CLAHE.
4. Pengurangan noise menggunakan median filtering.
5. Penajaman citra (dinonaktifkan dengan tajam_k = 0.0).

### Hasil Pengujian
- Pengujian kontras bercak dilakukan pada 40 citra berbercak.
- Pengujian variasi intensitas dilakukan pada 20 citra sehat.
- Rata-rata perubahan standar deviasi citra sehat: -10.864%.
- Kontras bercak meningkat pada 9 dari 10 kombinasi kelas dan kondisi pencahayaan.

### File Hasil
- `hasil/param_praproses.json`
- `hasil/b5_hasil_kb_40_citra.csv`
- `hasil/b5_tabel12_perbandingan_kb.csv`
- `hasil/b5_hasil_sehat_20_citra.csv`
- `hasil/b5_ringkasan_sehat.csv`
- `hasil/b5_panel_citra_sehat.png`
- `hasil/b5_diagram_alur_praproses.png`

### Reproducibility
1. Clone repository.
2. Buka notebook B5 di Google Colab.
3. Pastikan dataset tersedia di folder `data/sintetis/`.
4. Jalankan seluruh cell notebook dari awal sampai akhir.
5. Gunakan parameter yang tersimpan pada `hasil/param_praproses.json`.

Dataset sintetis dibuat menggunakan seed 1075 agar proses pembangkitan data dapat direproduksi.

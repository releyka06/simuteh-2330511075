# SIMUTEH – Praktikum Computer Vision

Repository ini berisi dokumentasi dan hasil praktikum mata kuliah Computer Vision dengan studi kasus **SIMUTEH (Sistem Pemeriksaan Mutu Daun Teh Berbasis Citra)** untuk kelompok tani teh rakyat di Kabupaten Sukabumi. Proyek ini menerapkan pengolahan citra digital untuk menilai mutu daun teh dari **persentase bercak** pada permukaan daun, lalu menebak kelas mutu: **sehat**, **ringan**, atau **berat**.

SIMUTEH adalah alat bantu. Keputusan akhir mutu tetap berada pada petugas sortir.

## Identitas

- **Nama:** Releyka Nahya Kesuma
- **NIM:** 2330511075
- **Kelas:** TI-7B
- **SEED:** 1075 (empat digit terakhir NIM)
- **Dosen pengampu:** Asriyanik, M.T.
- **Program Studi:** Teknik Informatika
- **Universitas:** Universitas Muhammadiyah Sukabumi
- **Tahun Akademik:** 2026/2027

## Repository dan Versi

- **Repository GitHub:** https://github.com/releyka06/simuteh-2330511075
- **Tag versi terakhir:** `v0.8-cnn`

**Daftar tag versi repository:**

- `v0.1` (P1-P4)
- `v0.2-tepi`
- `v0.3-morfologi`
- `v0.4-segmentasi`
- `v0.5-fitur`
- `v0.6-geometri`
- `v0.7-klasifikasi`
- `v0.8-cnn`

## Tujuan Proyek

1. Menerapkan teknik pengolahan citra digital menggunakan Python dan OpenCV.
2. Menganalisis karakteristik warna dan kualitas citra daun teh.
3. Melakukan praproses, deteksi tepi, morfologi, dan segmentasi daun serta bercak.
4. Mengekstraksi fitur warna, bentuk, dan tekstur.
5. Menerapkan transformasi geometri dan pencocokan citra.
6. Membangun model klasifikasi mutu daun teh.
7. Membandingkan fitur rekayasa (Machine Learning) dengan CNN dan transfer learning.

## Dataset

Dataset **sintetis** dibangkitkan dengan `src/buat_dataset_sintetis.py` memakai SEED 1075.

- 60 citra daun teh: 20 sehat, 20 ringan, 20 berat.
- Lima kondisi cahaya: normal, gelap, terang, kontras rendah, bayangan.
- Setiap citra punya `mask_daun`, `mask_bercak`, dan `label.csv` (kelas, kondisi cahaya, persen bercak) sebagai acuan.
- Tidak ada foto lapangan yang dipakai.

Folder `data/` tidak disimpan di repository karena dapat dibangkitkan ulang dari SEED yang sama.

## Teknologi yang Digunakan

Python, OpenCV (`cv2` 4.14.0 saat dijalankan), NumPy, Pandas, Matplotlib, Scikit-learn, TensorFlow dan Keras, Google Colab, Git dan GitHub. Versi lengkap ada di `requirements.txt`.

## Cara Menjalankan Proyek

1. Buka notebook di folder `notebook/` menggunakan **Google Colab**.
2. Pastikan sel identitas berisi `NIM = "2330511075"` (SEED 1075 dihitung otomatis).
3. Jalankan **Runtime > Restart session and run all**. Dataset dibangkitkan ulang dari SEED.
4. Sel terakhir tiap notebook membuat `Kode_Pxx_NIM.zip` (folder kerja pertemuan tersebut).

Hasil pelatihan P12 dapat sedikit berbeda antar-runtime karena GPU tidak sepenuhnya deterministik.

## Struktur Repository

```text
simuteh-2330511075/
│
├── data/            dataset sintetis (tidak disimpan di repo)
├── hasil/           tabel, gambar, dan parameter (param_*.json)
├── laporan/         laporan dan slide evaluasi, logbook, progress report P7
├── notebook/        notebook P1-P12 (sudah dijalankan, lengkap dengan output)
├── src/             modul: praproses, bercak, utils_cv, utils_tepi, geometri,
│                    simulasi, buat_dataset_sintetis
├── requirements.txt
└── README.md
```

---

# Dokumentasi Praktikum

## P1-P4: Lingkungan, Citra Warna, Histogram, dan Penapisan

Tahap akuisisi dan praproses. Notebook: `B1_lingkungan`, `B2_citra_warna`, `B3_histogram`, `B4_penapisan`, `B5_praproses`.

**Hasil praktikum:**

- Menyiapkan lingkungan Colab, struktur folder, dan dataset sintetis.
- Memisahkan kanal warna (B, G, R, H, S, V, Gray) dan menghitung Kontras Bercak (KB) per kanal. **Kanal R** memberi KB tertinggi pada semua kondisi cahaya.
- Menganalisis histogram pada berbagai kondisi cahaya.
- Membandingkan penapis untuk meredam derau dan memilih parameter praproses (penyesuaian ukuran, koreksi gamma, CLAHE, penapis median).
- Laporan dan slide evaluasi P1-P4 ada di `laporan/`.

**Tag versi:** `v0.1`

## P5: Deteksi Tepi

Notebook: `P5_tepi`.

**Hasil praktikum:**

- Menghitung gradien Sobel, Prewitt, dan Laplacian secara manual dan memverifikasinya dengan OpenCV.
- Membandingkan Sobel, Prewitt, LoG, dan Canny pada citra mentah dan praproses, kanal Gray dan R.
- Menguji sembilan kombinasi sigma dan ambang Canny.
- Praproses menaikkan F1 tepi pada semua operator. Canny kanal R paling stabil (F1 sekitar 0,986).
- Tepi saja tidak cukup untuk menghitung luas bercak, sehingga diperlukan segmentasi area.

**Tag versi:** `v0.2-tepi`

## P6: Morfologi dan Analisis Bercak

Notebook: `P6_morfologi`.

**Hasil praktikum:**

- Opening dan closing dengan elemen struktur **persegi 7x7**.
- Komponen terhubung konektivitas 8, dengan penyaringan luas, kebulatan, dan rasio aspek.
- Modul `src/bercak.py` dilengkapi dan dievaluasi pada 60 citra.

**Hasil evaluasi:**

- Akurasi kelas: 95,0% (57 dari 60 citra).
- Galat absolut rerata persen bercak: 0,525 poin persentase.
- Korelasi persen prediksi dan acuan: 0,939.
- Kesalahan: 1 daun sehat dinilai berbercak (teh_016), 2 daun berbercak dinilai sehat (teh_025 dan teh_029).

**Tag versi:** `v0.3-morfologi`

## P7: Segmentasi Citra

Notebook: `P7_segmentasi`.

**Hasil praktikum:**

- Membandingkan segmentasi mask daun: ambang global, ambang adaptif, Otsu, K-means, dan region growing (kanal Gray dan S). Watershed dipakai untuk memisahkan bercak.
- Metode terbaik: **Otsu pada kanal S + perapian mask** (rerata IoU daun 0,993; IoU kondisi terburuk 0,983 pada kontras rendah; waktu sekitar 9,4 ms per citra).
- Modul `src/segmentasi.py` ditambahkan. Rangkaian P7 dibandingkan dengan P6 pada 60 citra: akurasi kelas naik dari 0,967 menjadi 0,983, galat jumlah bercak turun dari 0,433 menjadi 0,200, IoU bercak naik dari 0,763 menjadi 0,801.
- Bahan progress report pra-UTS ada di `laporan/p7_progress_report.md`.

**Tag versi:** `v0.4-segmentasi`

## P8: Ujian Tengah Semester

P8 adalah UTS, sehingga tidak ada praktikum.

## P9: Ekstraksi Fitur

Notebook: `P9_fitur`.

**Hasil praktikum:**

- Mengekstraksi fitur warna, bentuk (luas, kebulatan, momen Hu), tekstur (GLCM, LBP), dan fitur turunan proyek (persen bercak, jumlah bercak, persen kuning, rerata luas bercak).
- Fitur dinilai dengan rasio F: **rerata luas bercak** (F_kelas 14,616), **jumlah bercak** (12,751), dan **hue02** (9,399) paling memisahkan kelas.
- Fitur rerata R, S, dan V ditolak karena lebih dipengaruhi cahaya (F_kondisi tinggi) daripada kelas mutu.
- Delapan fitur terpilih, distandardisasi dengan rerata dan simpangan baku dari data latih saja (mencegah kebocoran data).
- Tabel fitur proyek disusun sebagai luaran team-based project.

**Tag versi:** `v0.5-fitur`

## P10: Transformasi Geometri dan Pencocokan Citra

Notebook: `P10_geometri`.

**Hasil praktikum:**

- Menguji translasi, skala, rotasi, serta interpolasi NEAREST, LINEAR, CUBIC, dan INTER_AREA (modul `src/geometri.py` dan `src/simulasi.py`).
- Pelurusan nampan memakai **homografi** (4 titik). Normalisasi orientasi daun dengan momen orde dua menurunkan jarak HOG akibat rotasi.
- Pencocokan titik kunci dengan RANSAC: **SIFT** (keberhasilan 75%, galat median 0,52 piksel) lebih baik daripada ORB (63%, 1,19 piksel). Dengan pola acuan, keberhasilan SIFT naik menjadi 100%.
- Kondisi paling sulit dijajarkan: kontras rendah.

**Tag versi:** `v0.6-geometri`

## P11: Klasifikasi KNN dan SVM

Notebook: `P11_klasifikasi`.

**Hasil praktikum:**

- Data dibagi menjadi latih, validasi, dan uji.
- Dataset tahap 2: 300 citra sintetis (100 per kelas), dibagi berstrata 60/20/20 (latih, validasi, uji), `random_state` 1075.
- KNN terbaik: k = 1 pada fitur terpilih P9 dengan normalisasi (F1 makro validasi silang 0,996).
- **SVM linear (C = 1)**: akurasi dan F1 makro **1,000** pada uji tahap 2 (60 citra), dan **0,983** pada 60 citra P1-P10 (59 dari 60 benar; satu daun sehat teh_001 ditebak ringan).
- Pembagian acak per foto menghasilkan skor terlalu tinggi dibanding pembagian per daun (kebocoran data).
- SVM dengan fitur rekayasa menjadi pembanding utama pada P12.

**Tag versi:** `v0.7-klasifikasi`

## P12: CNN dan Transfer Learning

Notebook: `P12_CNN_2330511075`.

**Hasil praktikum:**

- Melatih CNN dari awal pada citra potongan daun.
- Menguji augmentasi data (flip, rotasi kecil, zoom kecil, kecerahan, kontras).
- Transfer learning MobileNetV2 (kepala saja) dan fine-tuning.
- Membandingkan semuanya dengan SVM fitur rekayasa dari P11, serta melihat peta oklusi.

**Perbandingan F1 makro pada data uji:**

| Metode | Akurasi uji | F1 makro uji |
|---|---:|---:|
| SVM fitur rekayasa (P11) | 1,000 | 1,000 |
| MobileNetV2 fine-tuning | 0,983 | 0,983 |
| MobileNetV2 kepala saja | 0,950 | 0,950 |
| CNN + augmentasi | 0,600 | 0,606 |
| CNN dari awal | 0,450 | 0,426 |

SVM dengan fitur rekayasa paling baik pada data sekecil ini (180 citra latih). Transfer learning jauh lebih baik daripada CNN dari awal. Pendekatan akhir proyek: **SVM dengan fitur rekayasa** sebagai pendekatan utama, dengan TL MobileNetV2 fine-tuning sebagai pembanding.

**Tag versi:** `v0.8-cnn`

---

## Kesimpulan

Proyek SIMUTEH dikembangkan bertahap, dari akuisisi dan praproses, deteksi tepi, morfologi, segmentasi, ekstraksi fitur, transformasi geometri, hingga klasifikasi dengan Machine Learning dan Deep Learning. Pada data sintetis ini, fitur rekayasa dengan SVM menghasilkan kinerja terbaik, dan transfer learning MobileNetV2 jauh melampaui CNN yang dilatih dari awal.

## Keterbatasan

- Data sintetis dan terlalu rapi (bercak berbentuk lingkaran); belum diuji pada foto daun teh nyata.
- Batas kelas mutu (0,1% dan 2,0%) ditentukan dari `label.csv` seluruh dataset, sehingga akurasi P6 cenderung terlalu optimistis (kebocoran data).
- Konversi 1 piksel = 0,4375 mm mengandalkan jarak kamera tetap 200 mm.
- Mask daun Otsu lemah pada kondisi kontras rendah.
- Validasi hanya 60 citra, sehingga selisih kecil antarmodel mudah berasal dari derau.

Hasil ini berlaku untuk dataset praktikum dan belum dapat digeneralisasikan ke seluruh kondisi daun teh di lapangan.

## Bagian yang Belum Selesai

Tidak ada. Seluruh TUGAS dan Jawaban Analisis P1-P12 sudah terisi, dan setiap notebook sudah dijalankan dari awal.

## Penggunaan Alat Bantu AI

Alat bantu AI generatif (Claude) dipakai untuk membantu merapikan jawaban analisis dan laporan, menjelaskan konsep, memeriksa kesesuaian angka dengan keluaran notebook, serta menyusun sel ZIP dan README ini. Kode dijalankan sendiri di Google Colab, seluruh angka bersumber dari keluaran notebook yang saya jalankan, isinya telah saya periksa kembali, dan saya bertanggung jawab atas seluruh isinya.

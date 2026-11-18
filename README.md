# SIMUTEH – Analisis Citra Daun Teh Berbasis Computer Vision

Studi kasus praktikum Computer Vision, Program Studi Teknik Informatika, Universitas Muhammadiyah Sukabumi (UMMI).

## Deskripsi Proyek

SIMUTEH merupakan proyek pengolahan citra digital untuk menganalisis kualitas visual daun teh berdasarkan keberadaan bercak pada permukaan daun.

Proyek ini mencakup tahapan pengenalan citra, analisis warna, histogram, penapisan, praproses, deteksi tepi, dan analisis morfologi bercak. Hasil analisis berupa luas bercak, persentase bercak terhadap luas daun, jumlah komponen bercak, serta klasifikasi kondisi daun.

Sistem ini merupakan alat bantu analisis. Keputusan akhir mengenai mutu daun tetap dilakukan oleh petugas.

## Struktur Proyek

    simuteh-2330511075/
    ├── hasil/
    │   ├── param_praproses.json
    │   ├── param_bercak.json
    │   ├── p5_f1_kondisi.png
    │   ├── p5_tabel_tepi.csv
    │   ├── p6_eksperimen_se.csv
    │   ├── p6_evaluasi_bercak.csv
    │   └── p6_komponen_benar_palsu.csv
    ├── notebook/
    │   ├── B1_lingkungan.ipynb
    │   ├── B2_citra_warna.ipynb
    │   ├── B3_histogram.ipynb
    │   ├── B4_penapisan.ipynb
    │   ├── B5_praproses.ipynb
    │   ├── P5_tepi.ipynb
    │   └── P6_morfologi.ipynb
    ├── src/
    │   ├── buat_dataset_sintetis.py
    │   ├── praproses.py
    │   ├── utils_cv.py
    │   ├── utils_tepi.py
    │   └── bercak.py
    ├── requirements.txt
    └── README.md

## Cara Menjalankan

1. Clone repository:

       git clone https://github.com/releyka06/simuteh-2330511075.git

2. Masuk ke direktori proyek:

       cd simuteh-2330511075

3. Pasang pustaka:

       pip install -r requirements.txt

4. Bangkitkan dataset sintetis:

       python src/buat_dataset_sintetis.py

5. Jalankan notebook secara berurutan menggunakan Jupyter Notebook atau Google Colab:

   - B1_lingkungan.ipynb
   - B2_citra_warna.ipynb
   - B3_histogram.ipynb
   - B4_penapisan.ipynb
   - B5_praproses.ipynb
   - P5_tepi.ipynb
   - P6_morfologi.ipynb

Disarankan menggunakan Restart & Run All untuk memastikan notebook dapat dijalankan dari awal hingga akhir.

## Modul Analisis Bercak

Modul `src/bercak.py` menyediakan fungsi `analisis_daun()` untuk melakukan analisis bercak pada citra daun teh.

Fungsi utama:

    analisis_daun(img_praproses, p=None)

Parameter:
- `img_praproses`: citra BGR hasil praproses.
- `p`: parameter analisis bercak tambahan. Jika tidak diberikan, fungsi menggunakan parameter bawaan.

Contoh penggunaan dari direktori utama proyek:

    import cv2
    from src.bercak import analisis_daun

    # Membaca citra yang sudah melalui tahap praproses
    img = cv2.imread("lokasi/citra_praproses.png")

    # Melakukan analisis bercak
    hasil = analisis_daun(img)

    print("Kelas daun:", hasil["kelas"])
    print("Persentase bercak:", hasil["persen_bercak"], "%")
    print("Jumlah bercak:", hasil["jumlah_bercak"])

Keluaran fungsi berupa dictionary yang berisi:
- `mask_daun`: mask area daun.
- `mask_bercak_awal`: mask bercak sebelum penyaringan.
- `mask_bercak`: mask bercak setelah penyaringan.
- `tabel_komponen`: informasi setiap komponen bercak.
- `jumlah_bercak`: jumlah komponen bercak.
- `luas_daun_px`: luas daun dalam piksel.
- `luas_bercak_px`: luas bercak dalam piksel.
- `persen_bercak`: persentase luas bercak terhadap luas daun.
- `kelas`: hasil klasifikasi kondisi daun.
- `parameter`: parameter yang digunakan dalam analisis.

Catatan: citra yang diberikan ke `analisis_daun()` harus berupa citra BGR hasil praproses, bukan citra mentah.

## Ringkasan Hasil P5 – Deteksi Tepi

Pengujian deteksi tepi dilakukan pada 60 citra daun teh.

Hasil evaluasi:
- Akurasi klasifikasi kondisi daun: 95% (57 dari 60 citra).
- Rata-rata selisih absolut persentase bercak: 0,525 poin persentase.
- Korelasi persentase bercak prediksi dengan acuan: 0,939.

Hasil dan evaluasi disimpan dalam:
- `hasil/p5_f1_kondisi.png`
- `hasil/p5_tabel_tepi.csv`

## Ringkasan Hasil P6 – Morfologi dan Analisis Bercak

Pengujian morfologi dilakukan untuk mengevaluasi pengaruh bentuk dan ukuran elemen struktur terhadap hasil deteksi bercak.

Eksperimen mencakup variasi bentuk elemen struktur, yaitu persegi, elips, dan silang, serta variasi ukuran elemen struktur 3, 5, dan 7.

### Hasil Evaluasi

Pengujian dilakukan pada 60 citra daun teh dengan hasil:

| Metrik | Hasil |
|---|---:|
| Jumlah citra | 60 |
| Akurasi klasifikasi | 95% |
| Rata-rata galat persentase bercak | 0,525 poin persentase |
| Rata-rata galat jumlah bercak | 0,5167 |

Confusion matrix:

| Kelas aktual | Prediksi berat | Prediksi ringan | Prediksi sehat |
|---|---:|---:|---:|
| Berat | 20 | 0 | 0 |
| Ringan | 0 | 18 | 2 |
| Sehat | 0 | 1 | 19 |

Dari 60 citra, terdapat 57 prediksi kelas yang benar dan 3 prediksi yang salah.

Komponen bercak yang teridentifikasi:
- Komponen benar: 202.
- Komponen palsu: 191.

### Parameter Final

Parameter analisis bercak yang digunakan disimpan dalam `hasil/param_bercak.json`.

| Parameter | Nilai |
|---|---:|
| Kanal | 2 (R) |
| k | 4,0 |
| Bentuk elemen struktur | Persegi |
| Ukuran opening | 7 |
| Ukuran closing | 7 |
| Luas minimum | 20 |
| Kebulatan minimum | 0,5 |
| Rasio aspek maksimum | 1,8 |
| Batas kelas ringan | 0,1% |
| Batas kelas berat | 2,0% |
| mm per piksel | 0,4375 |

### Hasil Eksperimen Morfologi

Berdasarkan rata-rata IoU pada kelompok kelas dan parameter yang diuji, peningkatan ukuran elemen struktur cenderung meningkatkan nilai IoU pada kelas ringan dan berat dalam eksperimen ini.

Nilai IoU kelas sehat tidak tersedia (NaN) karena tidak terdapat area bercak acuan pada kelas tersebut.

Hasil eksperimen disimpan dalam:
- `hasil/p6_eksperimen_se.csv`
- `hasil/p6_evaluasi_bercak.csv`
- `hasil/p6_komponen_benar_palsu.csv`

## Seed

Seed yang digunakan dalam pembangkitan dataset sintetis:

    SEED = 1075

Nilai tersebut menggunakan empat digit terakhir NIM.

## Catatan

Hasil pengujian diperoleh dari dataset praktikum yang digunakan dalam proyek ini. Kinerja pada citra daun teh nyata dapat berbeda karena variasi pencahayaan, bayangan, tekstur, dan karakteristik bercak. Oleh karena itu, hasil analisis digunakan sebagai alat bantu dan tetap memerlukan pemeriksaan petugas.

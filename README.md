# SIMUTEH - Evaluasi Praktikum P1-P4 Computer Vision

Sistem Pemeriksaan Mutu Daun Teh berbasis citra (dataset sintetis).

## Cara menjalankan
1. Buka folder repository ini dari Google Drive di Google Colab.
2. Bangkitkan dataset: `python src/buat_dataset_sintetis.py` dari folder utama. SEED yang dipakai: 1075 (4 digit terakhir NIM).
3. Jalankan notebook B1 sampai B5 di folder `notebook/` secara berurutan dengan Restart and Run All.
4. Versi pustaka ada di `requirements.txt`.

## Parameter praproses final
~~~json
{
  "lebar": 640,
  "gamma": 1.2,
  "clahe_clip": 1.0,
  "clahe_tile": 16,
  "penapis": "median",
  "kernel": 5,
  "sigma": 1.0,
  "tajam_k": 0.0
}
~~~
Disimpan di `hasil/param_praproses.json`. Urutan: ubah ukuran, gamma, CLAHE kanal V, redam derau (median), penajaman tidak dipakai.

## Ringkasan hasil
KB kanal R sebelum dan sesudah praproses (40 citra berbercak):
~~~
       kondisi  KB_sebelum  KB_sesudah  perubahan_%
        normal        8.92       17.06        91.25
         gelap        9.64       24.56       154.78
        terang        6.07        9.83        61.91
kontras_rendah        3.60        9.33       158.97
      bayangan        4.87        9.82       101.68
~~~
Uji bercak palsu, std daun sehat kanal R (20 citra sehat):
~~~
       kondisi  std_sebelum  std_sesudah  perubahan_%
        normal         9.80         6.49       -33.72
         gelap        10.35         4.11       -60.36
        terang        13.03         7.58       -41.81
kontras_rendah        10.52         4.68       -55.56
      bayangan        12.16         7.09       -41.65
~~~

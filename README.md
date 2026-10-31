# SIMUTEH - Praproses Citra Daun Teh (Evaluasi P1-P4)

Studi kasus Computer Vision, Teknik Informatika UMMI.

## Cara menjalankan
1. Pasang pustaka: `pip install -r requirements.txt`
2. Bangkitkan dataset: `python src/buat_dataset_sintetis.py`
3. Jalankan notebook di folder `notebook/` berurutan B1 sampai B5 (Restart & Run All).

## SEED
SEED = 1075 (4 digit terakhir NIM)

## Ringkasan hasil
- Kanal terpilih: R (indeks BGR 2)
- Parameter final: lihat `hasil/param_praproses.json`
- KB sebelum dan sesudah praproses: `hasil/b5_tabel12.csv`
- Uji bercak palsu kelas sehat: `hasil/b5_uji_sehat.csv` dan `hasil/b5_bercak_palsu.csv`

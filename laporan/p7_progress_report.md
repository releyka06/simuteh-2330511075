# Progress Report Pra-UTS SIMUTEH | Releyka Nahya Kesuma (233511075)

1. Masalah dan pengguna: penilaian mutu daun teh oleh petugas sortir kelompok tani; keluaran kelas mutu, persen bercak, dan jumlah bercak.

2. Data citra dan izinnya: 60 citra sintetis (SEED 1075), 3 kelas x 5 kondisi cahaya; rencana akuisisi foto nyata dan izin: direncanakan mengambil foto daun teh nyata setelah memperoleh persetujuan dan izin dari mitra atau pemilik kebun.

3. Rangkaian praproses: {"lebar": 640, "gamma": "auto", "clahe_clip": 1.0, "clahe_tile": 4, "clahe_otomatis": true, "batas_tidak_rata": 0.65, "penapis": "median", "kernel": 3, "sigma": 1.0, "tajam_k": 0.0}

4. Hasil segmentasi: metode mask daun terbaik = Otsu S + dirapikan (rerata IoU 0.993,
   kondisi terburuk kontras_rendah = 0.983);
   rangkaian P7: akurasi kelas 0.983, galat persen bercak 0.286,
   galat jumlah bercak 0.20, IoU bercak 0.801.

5. Umpan balik mitra atas overlay (hasil/p7_overlay_panel.png): belum diperoleh; menunggu peninjauan dan masukan dari mitra terhadap hasil segmentasi.

6. Risiko dan rencana sesudah UTS: perbedaan kondisi citra sintetis dan foto nyata, pencahayaan, warna daun, serta bentuk bercak dapat memengaruhi hasil segmentasi. Setelah UTS akan dilakukan pengambilan foto nyata dengan izin mitra, pengujian metode pada foto nyata, evaluasi hasil, dan penyesuaian parameter.

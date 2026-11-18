"""bercak.py: analisis bercak SIMUTEH (dipakai ulang mulai P7)."""
import os
import json
import cv2
import numpy as np
import pandas as pd
from utils_tepi import mask_daun_awal, bercak_awal

PARAM_BERCAK = {
    "kanal": 2, "k": 4.0,
    "se_bentuk": "elips", "se_open": 5, "se_close": 5,
    "luas_min": 20, "bulat_min": 0.5, "rasio_maks": 1.8,
    "batas_ringan": 0.1, "batas_berat": 2.0,
    "mm_per_px": 0.4375,
}

_BENTUK = {"elips": cv2.MORPH_ELLIPSE, "persegi": cv2.MORPH_RECT,
           "silang": cv2.MORPH_CROSS}


def _se(p, uk):
    """Membuat structuring element dari bentuk dan ukuran."""
    bentuk = p.get("se_bentuk", "elips")
    if bentuk not in _BENTUK:
        raise ValueError("Bentuk SE tidak dikenal.")
    return cv2.getStructuringElement(_BENTUK[bentuk], (uk, uk))


def bersihkan(biner, p):
    """Opening membuang derau dan potongan tipis; closing menutup celah."""
    hasil = (biner > 0).astype(np.uint8) * 255
    if p.get("se_open", 0) > 0:
        hasil = cv2.morphologyEx(hasil, cv2.MORPH_OPEN, _se(p, p["se_open"]))
    if p.get("se_close", 0) > 0:
        hasil = cv2.morphologyEx(hasil, cv2.MORPH_CLOSE, _se(p, p["se_close"]))
    return hasil


def ukur_dan_saring(biner, p):
    """Mengembalikan mask tersaring dan tabel ukuran bercak yang lolos."""
    n, label, stats, centroid = cv2.connectedComponentsWithStats(
        (biner > 0).astype(np.uint8), connectivity=8)
    hasil = np.zeros(biner.shape, np.uint8)
    data = []
    for i in range(1, n):
        komponen = (label == i).astype(np.uint8)
        kontur, _ = cv2.findContours(komponen, cv2.RETR_EXTERNAL,
                                     cv2.CHAIN_APPROX_NONE)
        if not kontur:
            continue
        luas = int(stats[i, cv2.CC_STAT_AREA])
        keliling = cv2.arcLength(kontur[0], True)
        kebulatan = 0.0 if keliling == 0 else 4 * np.pi * luas / keliling ** 2
        w, h = cv2.minAreaRect(kontur[0])[1]
        rasio = max(w, h) / max(min(w, h), 1)
        if (luas >= p["luas_min"] and kebulatan >= p["bulat_min"]
                and rasio <= p["rasio_maks"]):
            hasil[komponen > 0] = 255
            data.append({
                "label": i, "luas_px": luas,
                "luas_mm2": round(luas * p["mm_per_px"] ** 2, 2),
                "keliling_px": round(keliling, 2),
                "kebulatan": round(kebulatan, 3),
                "rasio_aspek": round(rasio, 3),
                "cx": int(centroid[i][0]), "cy": int(centroid[i][1]),
            })
    kolom = ["label", "luas_px", "luas_mm2", "keliling_px",
             "kebulatan", "rasio_aspek", "cx", "cy"]
    return hasil, pd.DataFrame(data, columns=kolom)


def analisis_daun(img_praproses, p=None):
    """Masukan: citra BGR hasil praproses. Keluaran: kamus hasil analisis."""
    p = {**PARAM_BERCAK, **(p or {})}
    m_daun = mask_daun_awal(img_praproses)
    b_awal = bercak_awal(img_praproses, m_daun, kanal=p["kanal"], k=p["k"])
    b_akhir, tabel = ukur_dan_saring(bersihkan(b_awal, p), p)

    luas_daun = int(np.count_nonzero(m_daun))
    luas_bercak = int(np.count_nonzero(b_akhir))
    persen = 100.0 * luas_bercak / luas_daun if luas_daun else 0.0

    if persen < p["batas_ringan"]:
        kelas = "sehat"
    elif persen < p["batas_berat"]:
        kelas = "ringan"
    else:
        kelas = "berat"

    return {"mask_daun": m_daun, "mask_bercak_awal": b_awal,
            "mask_bercak": b_akhir, "tabel_komponen": tabel,
            "jumlah_bercak": len(tabel),
            "luas_daun_px": luas_daun, "luas_bercak_px": luas_bercak,
            "persen_bercak": round(persen, 3), "kelas": kelas,
            "parameter": p}


def simpan_param(p, path="../hasil/param_bercak.json"):
    """Simpan parameter lengkap (bawaan + perubahan) ke JSON."""
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump({**PARAM_BERCAK, **p}, f, indent=4, ensure_ascii=False)

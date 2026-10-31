import os
import json
import cv2
import numpy as np

PARAM_BAWAAN = {
    "lebar": 640,
    "gamma": 1.0,
    "clahe_clip": 2.0,
    "clahe_tile": 8,
    "penapis": "median",
    "kernel": 3,
    "sigma": 1.0,
    "tajam_k": 0.0
}

def praproses(img_bgr, p=None):
    p = {**PARAM_BAWAAN, **(p or {})}

    tinggi, lebar = img_bgr.shape[:2]
    lebar_baru = p["lebar"]
    tinggi_baru = int(tinggi * lebar_baru / lebar)

    img = cv2.resize(
        img_bgr, (lebar_baru, tinggi_baru),
        interpolation=cv2.INTER_AREA
    )

    if p["gamma"] != 1.0:
        tabel = np.array([
            ((i / 255.0) ** p["gamma"]) * 255
            for i in range(256)
        ]).clip(0, 255).astype(np.uint8)
        img = cv2.LUT(img, tabel)

    if p["clahe_clip"] > 0:
        hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
        clahe = cv2.createCLAHE(
            clipLimit=p["clahe_clip"],
            tileGridSize=(p["clahe_tile"], p["clahe_tile"])
        )
        hsv[:, :, 2] = clahe.apply(hsv[:, :, 2])
        img = cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)

    jenis = p["penapis"]
    kernel = p["kernel"]

    if jenis == "rerata":
        img = cv2.blur(img, (kernel, kernel))
    elif jenis == "gaussian":
        img = cv2.GaussianBlur(img, (kernel, kernel), p["sigma"])
    elif jenis == "median":
        img = cv2.medianBlur(img, kernel)
    elif jenis != "none":
        raise ValueError("Jenis penapis tidak dikenal.")

    if p["tajam_k"] > 0:
        blur = cv2.GaussianBlur(img, (5, 5), 1.0)
        img = cv2.addWeighted(
            img, 1 + p["tajam_k"], blur, -p["tajam_k"], 0
        )

    return img



def simpan_param(p, path=None):
    """Menyimpan parameter praproses ke file JSON."""

    p = p or {}

    if path is None:
        root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        path = os.path.join(root, "hasil", "param_praproses.json")

    os.makedirs(os.path.dirname(path), exist_ok=True)

    with open(path, "w", encoding="utf-8") as f:
        json.dump({**PARAM_BAWAAN, **p}, f, indent=2)

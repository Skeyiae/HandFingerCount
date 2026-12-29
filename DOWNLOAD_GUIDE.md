# 📥 PANDUAN DOWNLOAD LENGKAP

## 🎯 Yang Harus Di-Download

### 1️⃣ Python 3.8+ (WAJIB - ~25 MB installer)

**Link Download:**
👉 https://www.python.org/downloads/

**Cara Install:**
1. Klik download Python terbaru (3.11 atau 3.12)
2. Jalankan installer
3. ⚠️ **CENTANG "Add Python to PATH"** (penting!)
4. Klik "Install Now"
5. Tunggu ~5 menit
6. Klik "Close"

**Verify:**
```bash
# Buka CMD (tekan Win + R, ketik cmd)
python --version
# Harus tampil: Python 3.x.x

pip --version
# Harus tampil: pip x.x.x
```

---

### 2️⃣ Dependencies (YOLO, OpenCV, dll - ~2-3 GB)

**Cara Install:**

Buka CMD di folder project:
```bash
cd C:\Users\User\Music\YoloProject
pip install -r requirements.txt
```

Atau double-click file: **setup.bat** (sudah saya buatkan!)

**Yang akan di-download:**
- ultralytics (YOLO) - ~50 MB
- torch (PyTorch) - ~1.5 GB ⚠️ paling besar
- opencv-python - ~40 MB
- flask - ~5 MB
- numpy, pandas, matplotlib - ~50 MB
- Dan lainnya

⏱️ Total waktu: 5-15 menit (tergantung internet)

---

### 3️⃣ Dataset Gestur Tangan (~100-500 MB)

#### Opsi A: Roboflow Universe (Recommended) ⭐

**Link:**
👉 https://universe.roboflow.com

**Langkah:**
1. Buka link di atas
2. Di search bar, ketik: **"hand gesture"**
3. Filter: "Object Detection"
4. Pilih dataset, contoh yang bagus:
   - "Hand Gesture Recognition Dataset"
   - "Finger Counting Dataset"
   - "Hand Gestures 1-10"
   
5. Klik dataset → Klik "Download"
6. Create account (gratis) atau login
7. Pilih format: **YOLOv8**
8. Klik "Continue" → "Download ZIP"
9. Extract ZIP file
10. Copy semua isi ke: `C:\Users\User\Music\YoloProject\data\`

**Struktur akhir harus:**
```
YoloProject\
└── data\
    ├── images\
    │   ├── train\      ← Ada file .jpg
    │   └── val\        ← Ada file .jpg
    ├── labels\
    │   ├── train\      ← Ada file .txt
    │   └── val\        ← Ada file .txt
    └── dataset.yaml    ← File konfigurasi
```

#### Opsi B: Kaggle

**Link:**
👉 https://www.kaggle.com/datasets

Search: "hand gesture" atau "finger counting"

#### Opsi C: Collect Sendiri (Advanced)

Jalankan setelah Python installed:
```bash
python collect_data.py
```

---

### 4️⃣ YOLOv8 Pretrained Weights (Auto-download)

Ini akan auto-download saat pertama kali training (~6 MB):
- yolov8n.pt (Nano)
- yolov8s.pt (Small)
- dll

Tidak perlu manual download!

---

## 📋 Checklist Download

```
[ ] Python 3.8+ installed
[ ] pip working (python -m pip --version)
[ ] Dependencies installed (pip install -r requirements.txt)
[ ] Dataset downloaded dari Roboflow
[ ] Dataset extracted ke data/ folder
[ ] Struktur folder benar (images/, labels/)
[ ] Ready to train! 🚀
```

---

## 🚀 Quick Start Setelah Download

```bash
# 1. Test instalasi
python test_installation.py

# 2. Training model (setelah dataset ready)
python train.py

# 3. Test dengan webcam
python detect.py

# 4. Test dengan web interface
python app.py
# Buka: http://localhost:5000
```

---

## 💾 Total Size

- Python installer: ~25 MB
- Dependencies: ~2-3 GB
- Dataset: ~100-500 MB
- YOLOv8 weights: ~6 MB (auto)
- **Total: ~2.5-4 GB**

Pastikan punya space cukup!

---

## ⚡ Automatic Setup

**Windows:**
Double-click: `setup.bat`

**Manual:**
```bash
cd YoloProject
python -m pip install --upgrade pip
pip install -r requirements.txt
python test_installation.py
```

---

## 🆘 Troubleshooting

### Error: Python not found
- Install Python dari python.org
- Centang "Add to PATH"
- Restart CMD/Terminal

### Error: pip not found
```bash
python -m ensurepip --upgrade
```

### Error: torch installation failed
```bash
# Install PyTorch manual
pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu
```

### Error: Access denied
- Run CMD as Administrator
- Atau install di virtual environment

### Slow download
- Gunakan WiFi yang stabil
- Download di waktu internet lancar
- Atau pakai mirror PyPI Indonesia

---

## 📞 Link Penting

| Item | Link |
|------|------|
| Python | https://www.python.org/downloads/ |
| Roboflow | https://universe.roboflow.com |
| Kaggle | https://www.kaggle.com/datasets |
| PyTorch | https://pytorch.org/get-started/locally/ |
| Troubleshooting | Baca TROUBLESHOOTING.md |

---

## ✅ Ready to Start!

Setelah semua di-download:
1. Buka: **START_HERE.md**
2. Follow: **QUICK_START.md**
3. Training: `python train.py`
4. Have fun! 🎉

---

**Good luck! 🚀**

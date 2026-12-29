# ⚡ QUICK START GUIDE

## 🚀 Mulai dalam 5 Menit!

### 1️⃣ Install Dependencies (2 menit)
```bash
pip install -r requirements.txt
```

### 2️⃣ Test Instalasi (1 menit)
```bash
python test_installation.py
```

### 3️⃣ Siapkan Dataset (Pilih salah satu)

**Opsi A: Gunakan Dataset dari Roboflow (Tercepat)**
1. Buka https://universe.roboflow.com
2. Cari "hand gesture" atau "finger counting"
3. Download format YOLOv8
4. Extract ke folder `data/`

**Opsi B: Buat Folder Structure Dulu**
```bash
python download_dataset.py
```
Lalu ikuti instruksi di terminal untuk persiapan dataset.

### 4️⃣ Training Model
```bash
python train.py
```
⏰ Waktu: 30-60 menit (dengan GPU) atau 2-4 jam (tanpa GPU)

### 5️⃣ Test Real-time!
```bash
python detect.py
```

---

## 🎯 Alur Kerja Cepat

```
1. Install → 2. Test → 3. Dataset → 4. Train → 5. Detect
```

---

## 📌 Perintah Penting

| Perintah | Fungsi |
|----------|--------|
| `python test_installation.py` | Cek instalasi |
| `python download_dataset.py` | Panduan dataset |
| `python train.py` | Training model |
| `python detect.py` | Deteksi real-time webcam |
| `python detect_image.py <file>` | Deteksi dari gambar |

---

## 🆘 Problem? Cek Ini!

### Dependencies Error
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### Model Not Found
```bash
# Copy model hasil training
copy runs\detect\hand_gesture_model\weights\best.pt models\hand_gesture_best.pt
```

### Webcam Error
Edit `detect.py` line 26:
```python
cap = cv2.VideoCapture(0)  # Coba ganti 0 dengan 1 atau 2
```

---

## 💡 Tips Cepat

1. **Pakai Google Colab** jika tidak punya GPU → Training gratis!
2. **Minimal 100 gambar per angka** untuk hasil bagus
3. **Variasi adalah kunci** → beda cahaya, background, posisi
4. **Test dulu dengan epochs=10** untuk cek apakah semuanya jalan

---

## 📚 Butuh Bantuan Detail?

Baca **PANDUAN_LENGKAP.md** untuk tutorial step-by-step lengkap!

---

Good luck! 🎉

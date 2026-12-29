# 📸 TIPS MEMBUAT DATASET BERKUALITAS

## 🎯 Prinsip Dasar

Dataset yang baik = Model yang baik!

**Rule of Thumb:**
- **Minimum:** 100 gambar per kelas
- **Good:** 200-300 gambar per kelas
- **Excellent:** 500+ gambar per kelas

---

## 📊 Komposisi Dataset

### Split Ratio
```
Training:   70-80%
Validation: 15-20%
Test:       10-15%
```

### Balance Antar Kelas
Pastikan setiap angka (1-10) punya jumlah gambar yang hampir sama:
```
Angka 1:  200 gambar
Angka 2:  195 gambar
Angka 3:  205 gambar
...
Angka 10: 198 gambar
```

❌ **Hindari imbalance:**
```
Angka 1:  500 gambar  <- Terlalu banyak
Angka 2:  50 gambar   <- Terlalu sedikit
```

---

## 🎨 Variasi yang Diperlukan

### 1. Pencahayaan
- ☀️ Terang (outdoor, siang hari)
- 🏠 Normal (indoor, lampu biasa)
- 🌙 Redup (indoor, malam)
- 💡 Lampu berbeda (LED, neon, kuning)

### 2. Background
- 🏠 Indoor (dinding, furniture)
- 🌳 Outdoor (taman, jalan)
- 📄 Polos (putih, hitam, abu-abu)
- 🎨 Kompleks (ramai, berwarna)

### 3. Jarak
- 📏 Dekat (tangan memenuhi 70% frame)
- 📐 Sedang (tangan 40-50% frame)
- 📍 Jauh (tangan 20-30% frame)

### 4. Posisi
- ⬅️ Kiri frame
- ⬆️ Tengah frame
- ➡️ Kanan frame
- 🔄 Atas/bawah frame

### 5. Orientasi Tangan
- 👆 Vertikal (jari ke atas)
- 👉 Horizontal (jari ke samping)
- ↗️ Diagonal (45 derajat)
- 🔄 Rotasi ringan

### 6. Kondisi
- 🖐️ Tangan bersih
- 💍 Dengan aksesoris (cincin, gelang)
- 👔 Lengan baju (panjang, pendek)
- 🎨 Warna kulit berbeda

---

## 📸 Teknik Capture

### Setup Ideal

**Kamera:**
- Resolusi: 640x640 atau 1280x720
- Format: JPG atau PNG
- Quality: Medium-High (tidak perlu RAW)

**Pencahayaan:**
- Hindari backlight (cahaya dari belakang)
- Hindari overexposure (terlalu terang)
- Hindari deep shadow (terlalu gelap)

**Background:**
- Jangan terlalu ramai (mengurangi noise)
- Kontras dengan warna kulit
- Bervariasi (jangan hanya 1 background)

### Checklist Per Capture Session

Untuk setiap angka, capture dengan kombinasi:

```
✅ 3 jenis pencahayaan
✅ 3 jenis background
✅ 3 jarak berbeda
✅ 3 posisi berbeda
✅ 2-3 orientasi berbeda

Total: ~50-80 variasi per angka
Ambil 2-4 foto per variasi = 150-200 gambar/angka
```

---

## 🎬 Workflow Recommended

### Metode 1: Manual Photography

```bash
1. Setup environment
   - Pilih background
   - Atur pencahayaan
   - Posisi kamera

2. Capture gestur
   - Fokus pada 1 angka
   - Ambil 20-30 foto dengan variasi posisi
   - Pindah background, repeat

3. Review & filter
   - Hapus foto blur
   - Hapus foto terlalu gelap/terang
   - Pastikan gestur jelas

4. Next gestur
   - Repeat untuk angka berikutnya
```

### Metode 2: Video to Frames

```bash
1. Record video (30 detik per angka)
   - Gerakkan tangan perlahan
   - Ubah posisi, jarak, orientasi
   - Ubah pencahayaan jika bisa

2. Extract frames
   python -c "
   import cv2
   cap = cv2.VideoCapture('video_angka_1.mp4')
   count = 0
   while True:
       ret, frame = cap.read()
       if not ret: break
       if count % 5 == 0:  # Every 5th frame
           cv2.imwrite(f'img_{count}.jpg', frame)
       count += 1
   "

3. Filter frames
   - Pilih yang terbaik
   - Hapus yang similar
```

### Metode 3: Automated Collection

Gunakan script yang sudah disediakan:
```bash
python collect_data.py
```

---

## 🏷️ Annotation Best Practices

### Menggunakan Roboflow (Recommended)

**Advantages:**
- ✅ Web-based, tidak perlu install
- ✅ Auto-suggest box
- ✅ Keyboard shortcuts
- ✅ Augmentation built-in
- ✅ Export ke berbagai format

**Workflow:**
1. Upload batch images (100-500 at a time)
2. Annotate dengan bounding box
3. Label: Satu, Dua, Tiga, dst
4. Review annotations
5. Generate dataset version
6. Apply augmentations (optional)
7. Export YOLOv8 format

**Tips Annotasi:**
- 📦 Box harus **tight** (pas dengan objek)
- 📦 Box tidak boleh terlalu besar atau kecil
- 📦 Include seluruh tangan + jari
- 📦 Jangan include objek lain dalam box

### Contoh Box yang Benar vs Salah

```
✅ BENAR:
┌──────────┐
│  🖐️      │  <- Box pas dengan gestur
└──────────┘

❌ SALAH - Terlalu Besar:
┌────────────────┐
│                │
│     🖐️        │  <- Terlalu banyak space
│                │
└────────────────┘

❌ SALAH - Terlalu Kecil:
┌────┐
│ 🖐️ │  <- Jari terpotong
└────┘
```

---

## 🔍 Quality Check

### Before Training - Review Dataset

**Visual Inspection:**
```bash
# Check random samples
import cv2
import os
import random

images = os.listdir('data/images/train')
sample = random.choice(images)

img = cv2.imread(f'data/images/train/{sample}')
label = open(f'data/labels/train/{sample.replace(".jpg", ".txt")}').read()

print(f"Image: {sample}")
print(f"Label: {label}")
cv2.imshow('Sample', img)
cv2.waitKey(0)
```

**Check Label Format:**
```python
# Script untuk validasi label
def validate_labels(label_dir):
    errors = []
    
    for label_file in os.listdir(label_dir):
        with open(os.path.join(label_dir, label_file)) as f:
            for line in f:
                parts = line.strip().split()
                
                # Check format
                if len(parts) != 5:
                    errors.append(f"{label_file}: Wrong format")
                    continue
                
                class_id, x, y, w, h = map(float, parts)
                
                # Check class ID (0-9 untuk 10 kelas)
                if class_id < 0 or class_id > 9:
                    errors.append(f"{label_file}: Invalid class {class_id}")
                
                # Check normalized values (0-1)
                if not (0 <= x <= 1 and 0 <= y <= 1 and 0 <= w <= 1 and 0 <= h <= 1):
                    errors.append(f"{label_file}: Values out of range")
    
    return errors

errors = validate_labels('data/labels/train')
if errors:
    print("⚠️  Errors found:")
    for e in errors:
        print(f"   - {e}")
else:
    print("✅ All labels valid!")
```

---

## 📈 Augmentation Strategy

### Built-in YOLO Augmentation

Training script sudah include augmentation:
- Rotasi
- Flip horizontal
- Scale
- HSV adjustment
- Translation

### Additional Augmentation (Roboflow)

Recommended augmentations:
- ✅ Flip horizontal (50%)
- ✅ Rotation (-15° to +15°)
- ✅ Brightness (-20% to +20%)
- ✅ Blur (up to 1px)
- ⚠️ Crop (hati-hati, bisa potong jari)
- ❌ Flip vertical (tidak natural untuk gestur)

**Don't overdo it!**
- 2-3x augmentation sudah cukup
- Terlalu banyak augmentation = model sulit learn

---

## 💾 Dataset Organization

### File Naming Convention

**Good:**
```
gesture_1_light_indoor_01.jpg
gesture_1_light_indoor_02.jpg
gesture_2_dark_outdoor_01.jpg
```

**Avoid:**
```
IMG_001.jpg  <- Tidak deskriptif
photo.jpg    <- Tidak informatif
test.jpg     <- Ambigu
```

### Folder Structure

```
project/
├── data/
│   ├── raw/              # Original unprocessed images
│   │   ├── gesture_1/
│   │   ├── gesture_2/
│   │   └── ...
│   ├── images/           # Processed dataset
│   │   ├── train/
│   │   └── val/
│   └── labels/           # YOLO annotations
│       ├── train/
│       └── val/
└── backup/               # Backup dataset
```

---

## 🎯 Target Metrics

After training dengan dataset yang baik:

```
mAP50:     > 0.85  ✅
mAP50-95:  > 0.65  ✅
Precision: > 0.90  ✅
Recall:    > 0.85  ✅
```

Jika metrics di bawah target:
1. ➕ Tambah data
2. 🔍 Review annotation quality
3. 📊 Check class balance
4. 🎨 Tambah variasi

---

## 📚 Resources

**Annotation Tools:**
- Roboflow: https://roboflow.com
- LabelImg: https://github.com/heartexlabs/labelImg
- CVAT: https://www.cvat.ai

**Public Datasets:**
- Roboflow Universe: https://universe.roboflow.com
- Kaggle: https://www.kaggle.com/datasets

**Tutorials:**
- Ultralytics Docs: https://docs.ultralytics.com
- Roboflow Blog: https://blog.roboflow.com

---

Sukses membuat dataset! 🚀

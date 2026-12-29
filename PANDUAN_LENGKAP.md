# 📚 PANDUAN LENGKAP - Deteksi Gestur Tangan dengan YOLO

## 🎯 Apa itu YOLO?

**YOLO (You Only Look Once)** adalah algoritma deteksi objek real-time yang:
- Sangat cepat (dapat memproses video real-time)
- Akurat dalam mendeteksi objek
- Hanya memerlukan satu pass melalui jaringan neural
- Cocok untuk aplikasi real-time seperti deteksi gestur

### Versi YOLO yang Digunakan: YOLOv8
YOLOv8 adalah versi terbaru dari Ultralytics dengan:
- Performa lebih baik
- Lebih mudah digunakan
- Support Python API yang simple
- Training yang lebih cepat

---

## 📋 LANGKAH DEMI LANGKAH

### STEP 1: Setup Environment

#### 1.1. Install Python
Pastikan Python 3.8 atau lebih baru sudah terinstal:
```bash
python --version
```

#### 1.2. Buat Virtual Environment (Recommended)
```bash
# Buat virtual environment
python -m venv venv

# Aktifkan virtual environment
# Windows:
venv\Scripts\activate

# Linux/Mac:
source venv/bin/activate
```

#### 1.3. Install Dependencies
```bash
pip install -r requirements.txt
```

#### 1.4. Test Instalasi
```bash
python test_installation.py
```

---

### STEP 2: Persiapan Dataset

Ini adalah bagian TERPENTING! Dataset menentukan seberapa baik model Anda.

#### Opsi A: Buat Dataset Sendiri (Recommended untuk pembelajaran)

**1. Kumpulkan Gambar**
- Ambil 150-200 foto untuk setiap angka (1-10)
- Gunakan berbagai kondisi:
  - Pencahayaan berbeda (terang, redup)
  - Latar belakang berbeda (polos, ramai)
  - Jarak berbeda (dekat, jauh)
  - Orientasi berbeda

**2. Annotate Gambar**

Gunakan **Roboflow** (paling mudah):
1. Buat akun di https://roboflow.com
2. Create New Project → Object Detection
3. Upload semua gambar
4. Annotate dengan menggambar kotak di sekitar gestur tangan
5. Beri label: Satu, Dua, Tiga, dst
6. Split dataset: 70% Train, 20% Valid, 10% Test
7. Export dalam format **YOLOv8**
8. Download dan extract ke folder `data/`

Atau gunakan **LabelImg**:
```bash
pip install labelImg
labelImg
```
- Buka folder gambar
- Klik "Create RectBox" untuk membuat kotak
- Beri label
- Simpan dalam format YOLO

**3. Organisasi Dataset**
Setelah annotate, struktur folder harus seperti ini:
```
data/
├── images/
│   ├── train/
│   │   ├── img1.jpg
│   │   ├── img2.jpg
│   │   └── ...
│   └── val/
│       ├── img1.jpg
│       └── ...
└── labels/
    ├── train/
    │   ├── img1.txt
    │   ├── img2.txt
    │   └── ...
    └── val/
        ├── img1.txt
        └── ...
```

#### Opsi B: Download Dataset Siap Pakai

**Dari Roboflow Universe:**
1. Kunjungi https://universe.roboflow.com
2. Cari "hand gesture numbers" atau "finger counting"
3. Pilih dataset yang cocok
4. Download dalam format YOLOv8
5. Extract ke folder project

**Contoh Dataset Publik:**
- Hand Gesture Recognition Dataset
- ASL Numbers Dataset
- Finger Counting Dataset

---

### STEP 3: Training Model

#### 3.1. Pastikan Dataset Siap
```bash
python download_dataset.py
```
Script ini akan:
- Membuat struktur folder
- Menampilkan panduan dataset

#### 3.2. Jalankan Training
```bash
python train.py
```

**Parameter Training yang Bisa Disesuaikan:**

Di file `train.py`, edit bagian ini:
```python
results = model.train(
    epochs=100,        # Ubah jadi 50 untuk testing cepat
    imgsz=640,        # Ukuran gambar (320, 416, 640)
    batch=16,         # Kurangi jika RAM/VRAM tidak cukup
    device='cpu',     # Ubah jadi 'cuda' jika punya GPU
)
```

**Tips Training:**
- **Tanpa GPU:** epochs=50, batch=8, waktu ~2-4 jam
- **Dengan GPU:** epochs=100, batch=16, waktu ~30-60 menit
- **Testing cepat:** epochs=10, batch=4, waktu ~10 menit

#### 3.3. Monitor Training

Hasil training akan tersimpan di:
```
runs/detect/hand_gesture_model/
├── weights/
│   ├── best.pt      # Model terbaik
│   └── last.pt      # Model epoch terakhir
├── results.png      # Grafik training
├── confusion_matrix.png
└── ...
```

Buka `results.png` untuk melihat:
- Loss curve
- Precision
- Recall
- mAP (mean Average Precision)

---

### STEP 4: Testing Model

#### 4.1. Test dengan Gambar Statis
```bash
python detect_image.py test_images/gesture_1.jpg
```

Tambahkan confidence threshold:
```bash
python detect_image.py test_images/gesture_1.jpg 0.7
```

#### 4.2. Test dengan Webcam Real-time
```bash
python detect.py
```

**Kontrol Keyboard:**
- `q` - Keluar
- `s` - Screenshot
- `+` - Naikkan confidence threshold
- `-` - Turunkan confidence threshold

---

### STEP 5: Evaluasi dan Optimasi

#### 5.1. Metrik Evaluasi

**mAP (mean Average Precision):**
- mAP50: Akurasi dengan IoU threshold 50%
- mAP50-95: Rata-rata dari IoU 50% hingga 95%
- Target: > 0.80 untuk aplikasi produksi

**Precision:** Seberapa akurat prediksi model
- Target: > 0.85

**Recall:** Seberapa banyak objek yang terdeteksi
- Target: > 0.80

#### 5.2. Jika Akurasi Rendah

**Solusi:**
1. **Tambah data training:**
   - Minimal 200 gambar per kelas
   - Variasi lebih banyak

2. **Augmentasi data lebih agresif:**
   Edit di `train.py`:
   ```python
   degrees=15.0,      # Rotasi lebih besar
   scale=0.7,         # Variasi skala
   flipud=0.5,        # Flip vertikal
   ```

3. **Gunakan model lebih besar:**
   ```python
   model = YOLO('yolov8s.pt')  # Ganti dari 'n' ke 's'
   ```

4. **Training lebih lama:**
   ```python
   epochs=200  # Dari 100 ke 200
   ```

5. **Adjust learning rate:**
   ```python
   lr0=0.001  # Learning rate lebih kecil
   ```

---

## 🎓 Memahami YOLO Lebih Dalam

### Bagaimana YOLO Bekerja?

1. **Input Image:** Gambar dimasukkan ke jaringan neural
2. **Grid Division:** Gambar dibagi menjadi grid (misal 7x7)
3. **Bounding Box Prediction:** Setiap grid memprediksi bounding box
4. **Class Prediction:** Setiap box memprediksi kelas objek
5. **Confidence Score:** Seberapa yakin model dengan prediksinya
6. **Non-Max Suppression:** Hapus box yang duplikat

### Format Label YOLO

File `.txt` untuk setiap gambar:
```
<class_id> <x_center> <y_center> <width> <height>
```

**Contoh:** `0 0.5 0.5 0.3 0.4`
- `0` = Class ID (angka 1)
- `0.5` = X center (tengah gambar horizontal)
- `0.5` = Y center (tengah gambar vertikal)
- `0.3` = Width (30% dari lebar gambar)
- `0.4` = Height (40% dari tinggi gambar)

Semua nilai dinormalisasi 0-1!

### Model Size Comparison

| Model | Size | Speed | mAP |
|-------|------|-------|-----|
| YOLOv8n | 3MB | Tercepat | 37.3 |
| YOLOv8s | 11MB | Cepat | 44.9 |
| YOLOv8m | 26MB | Medium | 50.2 |
| YOLOv8l | 44MB | Lambat | 52.9 |
| YOLOv8x | 68MB | Terlambat | 53.9 |

**Rekomendasi:**
- **Real-time di CPU:** Gunakan `yolov8n.pt`
- **Akurasi tinggi + GPU:** Gunakan `yolov8m.pt` atau `yolov8l.pt`

---

## 🐛 Troubleshooting

### Error: CUDA out of memory
**Solusi:**
```python
batch=8,  # Kurangi batch size
imgsz=416,  # Kurangi ukuran gambar
```

### Error: Model tidak ditemukan
**Solusi:**
```bash
# Copy model dari runs ke models
copy runs\detect\hand_gesture_model\weights\best.pt models\hand_gesture_best.pt
```

### Deteksi tidak akurat
**Penyebab:**
- Dataset terlalu sedikit
- Variasi data kurang
- Training terlalu cepat
- Confidence threshold terlalu tinggi

**Solusi:**
- Tambah data
- Training lebih lama
- Turunkan confidence ke 0.3-0.4

### Webcam tidak terbuka
**Solusi:**
```python
# Di detect.py, coba ubah camera index
cap = cv2.VideoCapture(1)  # Coba 0, 1, 2
```

---

## 📚 Resource Tambahan

### Dokumentasi
- YOLOv8: https://docs.ultralytics.com
- Roboflow: https://roboflow.com/docs
- OpenCV: https://docs.opencv.org

### Tutorial Video
- YOLOv8 Tutorial: Search "YOLOv8 Custom Dataset Training"
- Roboflow: "How to Annotate Images"

### Dataset Publik
- Roboflow Universe: https://universe.roboflow.com
- Kaggle Datasets: https://kaggle.com/datasets
- Google Dataset Search: https://datasetsearch.research.google.com

---

## 💡 Tips Pro

1. **Gunakan Google Colab untuk training gratis dengan GPU:**
   - Upload project ke Google Drive
   - Buat notebook di Colab
   - Enable GPU: Runtime → Change runtime type → GPU

2. **Monitor training dengan TensorBoard:**
   ```bash
   tensorboard --logdir runs/detect
   ```

3. **Export model ke format lain:**
   ```python
   model.export(format='onnx')  # ONNX
   model.export(format='tflite')  # TensorFlow Lite
   ```

4. **Hyperparameter tuning otomatis:**
   ```python
   model.tune(data='data/dataset.yaml', epochs=30)
   ```

---

## 🎯 Next Steps

Setelah model bekerja dengan baik:

1. **Deploy ke aplikasi web** dengan Flask/FastAPI
2. **Buat aplikasi mobile** dengan TensorFlow Lite
3. **Tambahkan gesture lebih kompleks** (OK, Peace, dll)
4. **Integrasikan dengan sistem kontrol** (Smart Home, Games)
5. **Optimize untuk edge devices** (Raspberry Pi, Jetson Nano)

---

## ❓ FAQ

**Q: Berapa lama waktu training?**
A: Tanpa GPU: 2-4 jam, Dengan GPU: 30-60 menit

**Q: Minimal spesifikasi komputer?**
A: CPU: i5+, RAM: 8GB, GPU: Optional (tapi sangat direkomendasikan)

**Q: Berapa banyak data yang dibutuhkan?**
A: Minimal 100 gambar per kelas, ideal 200-500 gambar

**Q: Apakah bisa pakai di Raspberry Pi?**
A: Bisa! Export model ke TensorFlow Lite untuk performa lebih baik

**Q: Bagaimana cara meningkatkan akurasi?**
A: 1) Tambah data, 2) Training lebih lama, 3) Gunakan model lebih besar, 4) Augmentasi lebih agresif

---

Selamat belajar! 🚀

# 🔧 TROUBLESHOOTING GUIDE

## 🐛 Common Errors & Solutions

### 1. Python Not Found

**Error:**
```
Python was not found
```

**Solusi:**
1. Install Python dari https://www.python.org/downloads/
2. Pastikan centang "Add Python to PATH" saat instalasi
3. Restart terminal setelah instalasi
4. Test dengan: `python --version`

---

### 2. pip install Error

**Error:**
```
ERROR: Could not find a version that satisfies the requirement...
```

**Solusi:**
```bash
# Upgrade pip terlebih dahulu
python -m pip install --upgrade pip

# Install ulang requirements
pip install -r requirements.txt

# Jika masih error, install satu per satu:
pip install ultralytics
pip install opencv-python
pip install torch torchvision
```

---

### 3. CUDA / GPU Not Detected

**Error:**
```
CUDA not available - using CPU
```

**Solusi:**

**Untuk NVIDIA GPU:**
1. Install NVIDIA Driver terbaru
2. Install CUDA Toolkit: https://developer.nvidia.com/cuda-downloads
3. Install PyTorch dengan CUDA support:
```bash
pip uninstall torch torchvision
pip install torch torchvision --index-url https://download.pytorch.org/whl/cu118
```

4. Test CUDA:
```python
import torch
print(torch.cuda.is_available())  # Harus True
```

**Jika tidak punya GPU:**
- Training akan lebih lambat tapi tetap bisa jalan
- Gunakan Google Colab (gratis, ada GPU)

---

### 4. Webcam Error

**Error:**
```
Error: Tidak dapat membuka webcam!
```

**Solusi:**

**Cek camera index:**
```python
# Edit detect.py, coba ubah camera index:
cap = cv2.VideoCapture(0)  # Coba 0, 1, atau 2
```

**Windows - Izin Kamera:**
1. Settings → Privacy → Camera
2. Enable "Allow apps to access your camera"
3. Pastikan Python/Terminal diizinkan

**Kamera dipakai aplikasi lain:**
- Tutup Zoom, Teams, Skype, dll
- Restart komputer

**Test camera:**
```python
import cv2
cap = cv2.VideoCapture(0)
print(cap.isOpened())  # Harus True
```

---

### 5. Model Not Found

**Error:**
```
Error: Model tidak ditemukan di models/hand_gesture_best.pt
```

**Solusi:**
```bash
# Copy model dari runs folder
copy runs\detect\hand_gesture_model\weights\best.pt models\hand_gesture_best.pt

# Atau edit detect.py dan ubah path:
model_path = 'runs/detect/hand_gesture_model/weights/best.pt'
```

---

### 6. Out of Memory (OOM)

**Error:**
```
RuntimeError: CUDA out of memory
```

**Solusi di train.py:**
```python
results = model.train(
    batch=4,          # Kurangi dari 16 ke 4
    imgsz=416,        # Kurangi dari 640 ke 416
    workers=2,        # Kurangi workers
)
```

**Atau gunakan CPU:**
```python
device='cpu'
```

---

### 7. Import Error

**Error:**
```
ModuleNotFoundError: No module named 'ultralytics'
```

**Solusi:**
```bash
# Install dependencies
pip install ultralytics opencv-python torch

# Pastikan virtual environment aktif (jika pakai)
# Windows:
venv\Scripts\activate

# Check instalasi
python test_installation.py
```

---

### 8. Dataset Error

**Error:**
```
Dataset not found or empty
```

**Solusi:**

**Pastikan struktur folder benar:**
```
data/
├── images/
│   ├── train/   <- Ada file .jpg di sini
│   └── val/     <- Ada file .jpg di sini
└── labels/
    ├── train/   <- Ada file .txt di sini
    └── val/     <- Ada file .txt di sini
```

**Check dataset.yaml:**
```yaml
path: ../data
train: images/train
val: images/val
```

**Path harus relatif atau absolut yang benar!**

---

### 9. Training Tidak Konvergen

**Problem:**
- Loss tidak turun
- mAP tetap rendah setelah banyak epoch

**Solusi:**

1. **Check Dataset:**
   - Minimal 100 gambar per kelas
   - Label benar dan akurat
   - Distribusi seimbang antar kelas

2. **Adjust Learning Rate:**
```python
lr0=0.001,  # Turunkan learning rate
```

3. **Training Lebih Lama:**
```python
epochs=200,  # Naikkan epochs
patience=50,  # Naikkan patience
```

4. **Gunakan Pretrained Weights:**
```python
model = YOLO('yolov8s.pt')  # Gunakan model lebih besar
```

5. **Augmentation:**
```python
degrees=15.0,
scale=0.7,
flipud=0.5,
```

---

### 10. Low Accuracy / False Detections

**Problem:**
- Model mendeteksi yang bukan gestur
- Confidence rendah
- Banyak false positive

**Solusi:**

1. **Tambah Data Training:**
   - 200+ gambar per kelas
   - Variasi lebih banyak

2. **Naikkan Confidence Threshold:**
```python
# Di detect.py
confidence_threshold = 0.7  # Naikkan dari 0.5
```

3. **Training Lebih Lama:**
   - 100+ epochs
   - Monitor validation metrics

4. **Data Quality:**
   - Pastikan annotasi akurat
   - Hapus gambar blur/rusak
   - Background bervariasi

5. **Post-processing:**
   - Tambahkan filter berdasarkan ukuran box
   - Temporal smoothing untuk video

---

### 11. Slow Inference

**Problem:**
- FPS rendah
- Lag saat real-time detection

**Solusi:**

1. **Gunakan Model Lebih Kecil:**
```python
model = YOLO('yolov8n.pt')  # Nano = tercepat
```

2. **Kurangi Resolusi:**
```python
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
```

3. **Gunakan GPU:**
```python
model = YOLO('model.pt')
results = model(frame, device='cuda')
```

4. **Export ke Format Optimized:**
```python
model.export(format='onnx')  # Lebih cepat
# atau
model.export(format='engine')  # TensorRT (paling cepat di NVIDIA)
```

---

### 12. Permission Denied

**Error:**
```
PermissionError: [WinError 32]
```

**Solusi:**
- Tutup semua aplikasi yang membuka file tersebut
- Jangan edit file saat training
- Run terminal sebagai Administrator

---

### 13. YOLOv8 Download Error

**Error:**
```
Error downloading yolov8n.pt
```

**Solusi:**

**Manual Download:**
1. Download dari: https://github.com/ultralytics/assets/releases/download/v0.0.0/yolov8n.pt
2. Simpan di folder project
3. Update path di code:
```python
model = YOLO('./yolov8n.pt')
```

**Atau gunakan mirror:**
```python
model = YOLO('yolov8n.pt', verbose=True)
```

---

### 14. Validation Metrics All Zero

**Problem:**
```
mAP50: 0.0000
Precision: 0.0000
```

**Penyebab:**
- Label tidak match dengan class di dataset.yaml
- Path dataset salah
- Validation set kosong

**Solusi:**

1. **Check class ID di labels:**
```
# File label: img1.txt
0 0.5 0.5 0.3 0.4  <- Class ID harus 0-9 (bukan 1-10)
```

2. **Check dataset.yaml:**
```yaml
nc: 10  # Harus sesuai jumlah kelas
names: ['Satu', 'Dua', ...]  # Index 0-9
```

3. **Verify validation set:**
```bash
dir data\images\val  # Harus ada gambar
dir data\labels\val  # Harus ada label
```

---

## 💡 Best Practices

### Untuk Menghindari Error:

1. ✅ **Selalu gunakan virtual environment**
2. ✅ **Test instalasi dulu:** `python test_installation.py`
3. ✅ **Start dengan dataset kecil** untuk testing
4. ✅ **Monitor training progress** via terminal
5. ✅ **Backup model** setelah training
6. ✅ **Validate model** sebelum production
7. ✅ **Git ignore file besar** (models, datasets)

### For Better Results:

1. 🎯 **Quality > Quantity** untuk dataset
2. 🎯 **Variasi adalah kunci** (lighting, angle, background)
3. 🎯 **Balance dataset** (jumlah gambar per kelas sama)
4. 🎯 **Augmentation** membantu generalisasi
5. 🎯 **Iterative improvement** (train → test → improve → repeat)

---

## 🆘 Masih Bermasalah?

### Diagnostic Checklist:

```bash
# 1. Check Python
python --version

# 2. Check pip
pip --version

# 3. Check dependencies
python test_installation.py

# 4. Check CUDA (optional)
python -c "import torch; print(torch.cuda.is_available())"

# 5. Check webcam
python -c "import cv2; cap=cv2.VideoCapture(0); print(cap.isOpened())"

# 6. Check dataset structure
dir data\images\train
dir data\labels\train
```

### Get Help:

1. **GitHub Issues:** https://github.com/ultralytics/ultralytics/issues
2. **Stack Overflow:** Tag `yolov8` atau `ultralytics`
3. **Ultralytics Docs:** https://docs.ultralytics.com
4. **Discord Community:** https://discord.gg/ultralytics

---

## 📊 Performance Expectations

### Training Time:
- **GPU (GTX 1060):** ~30-60 menit (100 epochs)
- **GPU (RTX 3060):** ~15-30 menit (100 epochs)
- **CPU (i5):** ~3-5 jam (100 epochs)

### Accuracy Targets:
- **Good:** mAP50 > 0.80
- **Great:** mAP50 > 0.90
- **Excellent:** mAP50 > 0.95

### Real-time FPS:
- **YOLOv8n + GPU:** 60-100 FPS
- **YOLOv8n + CPU:** 10-20 FPS
- **YOLOv8m + GPU:** 30-50 FPS
- **YOLOv8m + CPU:** 3-7 FPS

---

Semoga membantu! 🚀

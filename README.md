# 🖐️ Deteksi Gestur Tangan Angka 1-10 dengan YOLOv8

<div align="center">

**Real-time Hand Gesture Recognition System**

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![YOLOv8](https://img.shields.io/badge/YOLOv8-Ultralytics-00FFFF.svg)](https://github.com/ultralytics/ultralytics)
[![OpenCV](https://img.shields.io/badge/OpenCV-Latest-green.svg)](https://opencv.org/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Proyek computer vision untuk mengenali gestur jari angka 1 hingga 10 secara real-time menggunakan YOLOv8

[🚀 Quick Start](#-quick-start) •
[📚 Dokumentasi](#-dokumentasi) •
[💡 Examples](#-contoh-penggunaan) •
[🆘 Help](#-bantuan)

</div>

---

## ✨ Fitur Utama

- 🎯 **10 Gesture Classes** - Deteksi angka 1 sampai 10
- 📹 **Real-time Detection** - Proses video webcam langsung
- 🎨 **Bounding Box & Labels** - Visual feedback yang jelas
- 📊 **Confidence Score** - Tingkat kepercayaan deteksi
- ⚡ **Fast Inference** - Optimized untuk performa tinggi
- 🛠️ **Easy to Train** - Training script siap pakai
- 📱 **Flexible Deployment** - Web, mobile, atau edge device

---

## 🚀 Quick Start

### 1️⃣ Clone & Install
```bash
cd YoloProject
pip install -r requirements.txt
python test_installation.py
```

### 2️⃣ Prepare Dataset
```bash
# Option A: Download dari Roboflow
# Kunjungi: https://universe.roboflow.com
# Cari: "hand gesture" atau "finger counting"
# Download format: YOLOv8
# Extract ke: data/

# Option B: Gunakan helper script
python download_dataset.py
```

### 3️⃣ Train Model
```bash
python train.py
# ⏰ Waktu: 30-60 min (GPU) atau 2-4 jam (CPU)
```

### 4️⃣ Run Detection
```bash
# Real-time webcam
python detect.py

# Dari gambar
python detect_image.py test.jpg

# Validasi model
python validate.py
```

---

## 📚 Dokumentasi

Dokumentasi lengkap dalam Bahasa Indonesia tersedia:

| Dokumen | Deskripsi | Untuk Siapa? |
|---------|-----------|--------------|
| **[START_HERE.md](START_HERE.md)** | 👋 Panduan navigasi & overview | Everyone |
| **[QUICK_START.md](QUICK_START.md)** | ⚡ Setup 5 menit | Beginners |
| **[PANDUAN_LENGKAP.md](PANDUAN_LENGKAP.md)** | 📖 Tutorial detail & best practices | Learners |
| **[TIPS_DATASET.md](TIPS_DATASET.md)** | 📸 Cara membuat dataset berkualitas | Data Creators |
| **[TROUBLESHOOTING.md](TROUBLESHOOTING.md)** | 🔧 Solusi error & debugging | Problem Solvers |
| **[PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md)** | 🗺️ Struktur proyek & file organization | Navigators |
| **[EXAMPLES.md](EXAMPLES.md)** | 💡 Code examples & use cases | Developers |
| **[VISUAL_GUIDE.md](VISUAL_GUIDE.md)** | 🎨 Diagram & visual explanation | Visual Learners |
| **[SUMMARY_INDONESIA.md](SUMMARY_INDONESIA.md)** | 📋 Ringkasan lengkap proyek | Quick Reference |

**👉 Mulai di:** [START_HERE.md](START_HERE.md)

---

## 🛠️ Teknologi Stack

- **Language:** Python 3.8+
- **Deep Learning:** YOLOv8 (Ultralytics)
- **Computer Vision:** OpenCV
- **Framework:** PyTorch
- **Data Processing:** NumPy, Pandas
- **Visualization:** Matplotlib, Seaborn

---

## 📂 Project Structure

```
YoloProject/
│
├── 📚 Documentation/          # 9 file dokumentasi lengkap
│   ├── START_HERE.md         # 👈 MULAI DI SINI
│   ├── QUICK_START.md
│   ├── PANDUAN_LENGKAP.md
│   └── ...
│
├── 🐍 Scripts/
│   ├── train.py              # Training model
│   ├── detect.py             # Real-time detection
│   ├── validate.py           # Model validation
│   └── ...                   # 5 more helper scripts
│
├── 📁 Data/
│   ├── images/               # Training & validation images
│   ├── labels/               # YOLO format annotations
│   └── dataset.yaml          # Dataset configuration
│
└── 📦 Models/                # Trained models
```

**Detail struktur:** [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md)

---

## 🎯 Dataset Format

### YOLO Label Format
```
<class_id> <x_center> <y_center> <width> <height>
```
- Semua nilai dinormalisasi (0-1)
- class_id: 0-9 (untuk angka 1-10)

### Class Mapping
```
0: Satu    5: Enam
1: Dua     6: Tujuh
2: Tiga    7: Delapan
3: Empat   8: Sembilan
4: Lima    9: Sepuluh
```

---

## 📊 Expected Performance

| Metric | Target | Good | Excellent |
|--------|--------|------|-----------|
| **mAP50** | > 0.70 | > 0.80 | > 0.90 |
| **Precision** | > 0.75 | > 0.85 | > 0.95 |
| **Recall** | > 0.70 | > 0.80 | > 0.90 |
| **FPS (GPU)** | > 30 | > 60 | > 100 |
| **FPS (CPU)** | > 10 | > 15 | > 25 |

---

## 💡 Contoh Penggunaan

### Basic Detection
```python
from ultralytics import YOLO
import cv2

model = YOLO('models/hand_gesture_best.pt')
image = cv2.imread('test.jpg')
results = model(image)

# Display
annotated = results[0].plot()
cv2.imshow('Result', annotated)
cv2.waitKey(0)
```

### Real-time Webcam
```python
model = YOLO('models/hand_gesture_best.pt')
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    results = model(frame, conf=0.5)
    
    annotated = results[0].plot()
    cv2.imshow('Detection', annotated)
    
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
```

**Lebih banyak contoh:** [EXAMPLES.md](EXAMPLES.md)

---

## 🎓 Use Cases

### 🎮 Gaming & Entertainment
- Gesture-based game controls
- Virtual keyboard input
- Interactive storytelling

### 🏠 Smart Home
- Touchless device control
- Lighting & scene control
- Security access

### 📚 Education
- Interactive learning games
- Sign language training
- Math education tools

### 🎬 Media Control
- Video player controls
- Presentation tools
- Music player interface

**Detail use cases:** [EXAMPLES.md](EXAMPLES.md#-use-cases)

---

## 📈 Training Tips

### Dataset Quality
- ✅ Minimal 100-200 gambar per kelas
- ✅ Variasi pencahayaan (terang, redup, outdoor)
- ✅ Variasi background (polos, kompleks)
- ✅ Variasi jarak dan orientasi
- ✅ Annotasi akurat dan konsisten

### Training Parameters
```python
# Recommended untuk mulai
epochs = 100
batch = 16
imgsz = 640
model = 'yolov8n.pt'  # nano untuk speed

# Untuk akurasi lebih tinggi
epochs = 200
model = 'yolov8s.pt'  # small untuk balance
```

**Detail tips:** [TIPS_DATASET.md](TIPS_DATASET.md)

---

## 🆘 Bantuan

### 📖 Troubleshooting
Error atau masalah? Cek [TROUBLESHOOTING.md](TROUBLESHOOTING.md)

### 💬 Community
- **GitHub Issues:** [ultralytics/ultralytics](https://github.com/ultralytics/ultralytics/issues)
- **Discord:** [Ultralytics Discord](https://discord.gg/ultralytics)
- **Stack Overflow:** Tag `yolov8` atau `ultralytics`

### 📚 Resources
- **YOLOv8 Docs:** https://docs.ultralytics.com
- **Roboflow:** https://roboflow.com
- **OpenCV Docs:** https://docs.opencv.org

---

## 🚀 Next Steps

Setelah berhasil running, coba:

1. **📱 Deploy ke Web App** - Flask/FastAPI
2. **🤖 Mobile Integration** - TensorFlow Lite
3. **🏗️ Edge Deployment** - Raspberry Pi, Jetson
4. **🎯 Add More Gestures** - OK, Peace, Thumbs up
5. **🎮 Build Application** - Game controller, Smart home

**Contoh implementasi:** [EXAMPLES.md](EXAMPLES.md)

---

## 🤝 Contributing

Kontribusi sangat diterima! Silakan:
- 🐛 Report bugs via Issues
- 💡 Suggest features
- 🔧 Submit Pull Requests
- 📚 Improve documentation

---

## 📄 License

MIT License - bebas digunakan untuk personal dan komersial

---

## 👨‍💻 Author

Made with ❤️ for Indonesian developers

**Happy Coding! 🚀**

---

<div align="center">

**[⬆ Back to Top](#-deteksi-gestur-tangan-angka-1-10-dengan-yolov8)**

</div>

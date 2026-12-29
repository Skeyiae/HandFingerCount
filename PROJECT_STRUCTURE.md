# 📁 STRUKTUR PROYEK

## 🌳 Directory Tree

```
YoloProject/
│
├── 📂 data/                          # Dataset dan konfigurasi
│   ├── 📂 images/
│   │   ├── 📂 train/                # Gambar training (70-80%)
│   │   │   ├── img_001.jpg
│   │   │   ├── img_002.jpg
│   │   │   └── ...
│   │   └── 📂 val/                  # Gambar validation (20-30%)
│   │       ├── img_001.jpg
│   │       └── ...
│   ├── 📂 labels/
│   │   ├── 📂 train/                # Label YOLO untuk training
│   │   │   ├── img_001.txt          # Format: class x y w h
│   │   │   ├── img_002.txt
│   │   │   └── ...
│   │   └── 📂 val/                  # Label YOLO untuk validation
│   │       ├── img_001.txt
│   │       └── ...
│   └── 📄 dataset.yaml              # ⚙️ Konfigurasi dataset
│
├── 📂 models/                        # Model hasil training
│   └── hand_gesture_best.pt         # Model terbaik (akan dibuat)
│
├── 📂 runs/                          # Hasil training (auto-generated)
│   └── detect/
│       └── hand_gesture_model/
│           ├── weights/
│           │   ├── best.pt          # Model terbaik
│           │   └── last.pt          # Model epoch terakhir
│           ├── results.png          # Grafik training
│           ├── confusion_matrix.png
│           └── ...
│
├── 📂 results/                       # Hasil deteksi gambar
│   └── [output images]
│
├── 📂 screenshots/                   # Screenshot dari webcam
│   └── [captured images]
│
├── 📂 test_images/                   # Gambar untuk testing
│   └── [test images]
│
├── 🐍 train.py                       # ⭐ TRAINING model
├── 🐍 detect.py                      # ⭐ DETEKSI real-time (webcam)
├── 🐍 detect_image.py                # Deteksi dari gambar
├── 🐍 validate.py                    # Validasi performa model
├── 🐍 test_installation.py           # ⭐ Test setup
├── 🐍 download_dataset.py            # Setup folders & panduan
├── 🐍 collect_data.py                # Collect data dari webcam
├── 🐍 demo_pretrained.py             # Demo YOLO pretrained
│
├── 📄 requirements.txt               # Dependencies Python
├── 📄 .gitignore                     # Git ignore rules
│
├── 📚 START_HERE.md                  # 👈 MULAI DI SINI!
├── 📚 QUICK_START.md                 # Panduan cepat 5 menit
├── 📚 PANDUAN_LENGKAP.md             # Tutorial lengkap & detail
├── 📚 TIPS_DATASET.md                # Tips membuat dataset
├── 📚 TROUBLESHOOTING.md             # Solusi error
├── 📚 README.md                      # Overview proyek
└── 📚 PROJECT_STRUCTURE.md           # File ini
```

---

## 📊 Workflow Files

### 1️⃣ Setup Phase
```
test_installation.py     → Check dependencies
      ↓
download_dataset.py      → Setup folders & guide
      ↓
[Prepare Dataset]        → Collect & annotate
```

### 2️⃣ Training Phase
```
dataset.yaml             → Configure dataset
      ↓
train.py                 → Train model
      ↓
runs/detect/.../         → Training results
      ↓
validate.py              → Check performance
```

### 3️⃣ Inference Phase
```
models/best.pt           → Trained model
      ↓
detect.py                → Real-time webcam
   OR
detect_image.py          → Static image
```

---

## 🔄 Data Flow

```
📸 Images                           🏷️ Labels
   ↓                                   ↓
data/images/train/              data/labels/train/
   ↓                                   ↓
   └──────────────┬────────────────────┘
                  ↓
           📄 dataset.yaml
                  ↓
              🤖 YOLO
                  ↓
         Training Process
                  ↓
      ┌───────────┴───────────┐
      ↓                       ↓
  best.pt                 metrics
      ↓                       ↓
  Inference           Validation
      ↓
  🎯 Results
```

---

## 📝 File Descriptions

### Python Scripts

| File | Size | Purpose | Usage |
|------|------|---------|-------|
| `train.py` | ~3KB | Training model YOLO | `python train.py` |
| `detect.py` | ~4KB | Real-time webcam detection | `python detect.py` |
| `detect_image.py` | ~3KB | Detect dari gambar | `python detect_image.py img.jpg` |
| `validate.py` | ~3KB | Validasi model performance | `python validate.py` |
| `test_installation.py` | ~2KB | Test dependencies | `python test_installation.py` |
| `collect_data.py` | ~5KB | Collect images dari webcam | `python collect_data.py` |
| `download_dataset.py` | ~2KB | Setup & guide | `python download_dataset.py` |
| `demo_pretrained.py` | ~2KB | Demo YOLO pretrained | `python demo_pretrained.py` |

### Configuration Files

| File | Purpose | Edit? |
|------|---------|-------|
| `dataset.yaml` | Dataset config | ✅ Yes (paths, classes) |
| `requirements.txt` | Python dependencies | ⚠️ Maybe (add packages) |
| `.gitignore` | Git ignore rules | ⚠️ Maybe (add patterns) |

### Documentation Files

| File | Content | For Who? |
|------|---------|----------|
| `START_HERE.md` | Navigation guide | 👋 Everyone |
| `QUICK_START.md` | 5-min quick guide | ⚡ Beginners |
| `PANDUAN_LENGKAP.md` | Detailed tutorial | 📖 Learners |
| `TIPS_DATASET.md` | Dataset best practices | 📸 Data creators |
| `TROUBLESHOOTING.md` | Error solutions | 🔧 Problem solvers |
| `README.md` | Project overview | 📄 Quick ref |
| `PROJECT_STRUCTURE.md` | This file | 🗺️ Navigators |

---

## 🎯 Key Files by Task

### 🚀 Getting Started
```
1. START_HERE.md        # Read first
2. QUICK_START.md       # Follow steps
3. test_installation.py # Run test
```

### 📊 Dataset Preparation
```
1. TIPS_DATASET.md       # Read guidelines
2. collect_data.py       # Collect images (optional)
3. [Annotate images]     # Use Roboflow/LabelImg
4. data/images/          # Place images here
5. data/labels/          # Place labels here
6. dataset.yaml          # Configure paths
```

### 🎓 Training
```
1. train.py              # Run training
2. runs/detect/          # Check results
3. validate.py           # Validate model
4. models/best.pt        # Save best model
```

### 🎬 Inference
```
1. detect.py             # Webcam real-time
2. detect_image.py       # Image detection
3. results/              # View outputs
```

### 🆘 Help
```
1. TROUBLESHOOTING.md    # Error solutions
2. PANDUAN_LENGKAP.md    # Detailed guide
3. README.md             # Quick reference
```

---

## 📦 Generated Folders

Folder ini akan dibuat otomatis saat training/inference:

```
runs/                    # Training results (auto-generated)
├── detect/
│   └── hand_gesture_model/
│       ├── weights/
│       ├── results.png
│       └── ...
└── val/                 # Validation results

yolov8n.pt              # Pretrained model (auto-downloaded)
```

---

## 💾 Storage Requirements

### Minimum Setup (Testing)
```
Dataset:        ~100 MB  (10 classes x 100 images)
Model:          ~6 MB    (YOLOv8n)
Training temp:  ~200 MB
Total:          ~300 MB
```

### Production Setup
```
Dataset:        ~1-2 GB  (10 classes x 500 images)
Model:          ~6-25 MB (YOLOv8n to YOLOv8s)
Training temp:  ~500 MB
Total:          ~2-3 GB
```

---

## 🔐 Important Files - DO NOT DELETE

### Critical Files ❌
```
data/dataset.yaml         # Dataset configuration
models/hand_gesture_best.pt # Trained model
train.py                  # Training script
detect.py                 # Inference script
```

### Regenerable Files ✅
```
runs/                     # Can re-train
results/                  # Can re-generate
screenshots/              # Can re-capture
```

---

## 🗑️ Cleaning Up

### Safe to Delete
```
runs/                     # Training results
results/                  # Detection outputs
screenshots/              # Screenshots
test_images/              # Test images
*.pyc, __pycache__/       # Python cache
```

### Keep for Backup
```
models/hand_gesture_best.pt  # Trained model
data/                        # Original dataset
```

### DON'T Delete
```
*.py                      # All Python scripts
*.md                      # Documentation
requirements.txt          # Dependencies
dataset.yaml              # Configuration
```

---

## 📌 Quick Navigation

**Setup:**
- Dependencies → `requirements.txt`
- Test → `test_installation.py`
- Folders → `download_dataset.py`

**Dataset:**
- Config → `data/dataset.yaml`
- Images → `data/images/train/` & `data/images/val/`
- Labels → `data/labels/train/` & `data/labels/val/`

**Training:**
- Script → `train.py`
- Results → `runs/detect/hand_gesture_model/`
- Model → `models/hand_gesture_best.pt`

**Inference:**
- Webcam → `detect.py`
- Image → `detect_image.py`
- Results → `results/`

**Help:**
- Start → `START_HERE.md`
- Quick → `QUICK_START.md`
- Detail → `PANDUAN_LENGKAP.md`
- Errors → `TROUBLESHOOTING.md`

---

Happy coding! 🚀

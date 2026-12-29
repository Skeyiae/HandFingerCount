# 📁 Data Folder

## 📂 Struktur

```
data/
├── images/
│   ├── train/     ◄── Letakkan gambar training di sini (70-80%)
│   └── val/       ◄── Letakkan gambar validation di sini (20-30%)
├── labels/
│   ├── train/     ◄── Letakkan label training di sini (format YOLO)
│   └── val/       ◄── Letakkan label validation di sini (format YOLO)
└── dataset.yaml   ◄── Konfigurasi dataset (sudah ada)
```

## 📋 Cara Mengisi Dataset

### Opsi 1: Download dari Roboflow (Tercepat)
1. Kunjungi https://universe.roboflow.com
2. Cari "hand gesture" atau "finger counting"
3. Download format **YOLOv8**
4. Extract dan copy:
   - Gambar → `images/train/` dan `images/val/`
   - Label → `labels/train/` dan `labels/val/`

### Opsi 2: Buat Sendiri
1. Kumpulkan gambar (100-200 per angka)
2. Annotate dengan LabelImg atau Roboflow
3. Export format YOLO
4. Organize sesuai struktur di atas

## 📝 Format Label YOLO

Setiap file `.txt` berisi:
```
<class_id> <x_center> <y_center> <width> <height>
```

**Contoh:** `0 0.5 0.5 0.3 0.4`
- `0` = Class ID (Angka 1)
- `0.5 0.5` = Center point (normalized 0-1)
- `0.3 0.4` = Width & Height (normalized 0-1)

## 🎯 Class Mapping

```
0 = Angka 1     5 = Angka 6
1 = Angka 2     6 = Angka 7
2 = Angka 3     7 = Angka 8
3 = Angka 4     8 = Angka 9
4 = Angka 5     9 = Angka 10
```

## ✅ Checklist

- [ ] Dataset downloaded/collected
- [ ] Images placed in `images/train/` and `images/val/`
- [ ] Labels placed in `labels/train/` and `labels/val/`
- [ ] `dataset.yaml` configured correctly
- [ ] Ready to train!

## 💡 Tips

- **Minimum:** 100 gambar per kelas
- **Recommended:** 200+ gambar per kelas
- **Split:** 70-80% training, 20-30% validation
- **Variasi:** Pencahayaan, background, posisi berbeda

## 📚 Detail Panduan

Baca **TIPS_DATASET.md** di root folder untuk panduan lengkap membuat dataset berkualitas!

---

**Next Step:** Jalankan `python train.py` setelah dataset siap!

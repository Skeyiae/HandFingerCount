"""
Script helper untuk download contoh dataset dari Roboflow atau sumber lain
"""

import os

def print_dataset_info():
    """
    Menampilkan informasi tentang persiapan dataset
    """
    
    print("\n" + "=" * 70)
    print("📊 PANDUAN PERSIAPAN DATASET")
    print("=" * 70)
    
    print("\n1️⃣  OPSI 1: Buat Dataset Sendiri")
    print("-" * 70)
    print("   a. Kumpulkan gambar gestur tangan angka 1-10")
    print("      - Minimal 100-200 gambar per kelas")
    print("      - Variasi pencahayaan, latar belakang, posisi")
    print("      - Format: JPG, PNG, atau JPEG")
    print("")
    print("   b. Annotate gambar menggunakan tools:")
    print("      - LabelImg: https://github.com/heartexlabs/labelImg")
    print("      - Roboflow: https://roboflow.com (Recommended)")
    print("      - CVAT: https://www.cvat.ai")
    print("")
    print("   c. Export dalam format YOLO")
    print("      - Simpan di folder: data/images/ dan data/labels/")
    print("      - Split: 80% training, 20% validation")
    
    print("\n2️⃣  OPSI 2: Download Dataset dari Roboflow")
    print("-" * 70)
    print("   a. Buka Roboflow Universe:")
    print("      https://universe.roboflow.com")
    print("")
    print("   b. Cari dataset 'hand gesture' atau 'finger counting'")
    print("")
    print("   c. Download dalam format YOLOv8")
    print("")
    print("   d. Extract ke folder project ini:")
    print("      YoloProject/data/")
    
    print("\n3️⃣  OPSI 3: Gunakan Roboflow API (Automated)")
    print("-" * 70)
    print("   Contoh code untuk download:")
    print("""
   from roboflow import Roboflow
   
   rf = Roboflow(api_key="YOUR_API_KEY")
   project = rf.workspace("workspace-name").project("project-name")
   dataset = project.version(1).download("yolov8")
   """)
    
    print("\n📂 Struktur Folder Dataset yang Benar:")
    print("-" * 70)
    print("""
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
   """)
    
    print("\n📝 Format File Label (YOLO):")
    print("-" * 70)
    print("   <class_id> <x_center> <y_center> <width> <height>")
    print("   Contoh: 0 0.5 0.5 0.3 0.4")
    print("   Semua nilai dinormalisasi (0-1)")
    
    print("\n🎯 Class ID Mapping:")
    print("-" * 70)
    print("   0: Angka 1")
    print("   1: Angka 2")
    print("   2: Angka 3")
    print("   3: Angka 4")
    print("   4: Angka 5")
    print("   5: Angka 6")
    print("   6: Angka 7")
    print("   7: Angka 8")
    print("   8: Angka 9")
    print("   9: Angka 10")
    
    print("\n💡 Tips:")
    print("-" * 70)
    print("   - Gunakan augmentasi data untuk meningkatkan performa")
    print("   - Pastikan distribusi data seimbang antar kelas")
    print("   - Test dengan berbagai kondisi pencahayaan")
    print("   - Gunakan background yang bervariasi")
    
    print("\n" + "=" * 70)
    print("✅ Setelah dataset siap, jalankan: python train.py")
    print("=" * 70 + "\n")

def create_folder_structure():
    """
    Membuat struktur folder untuk dataset
    """
    folders = [
        'data/images/train',
        'data/images/val',
        'data/labels/train',
        'data/labels/val',
        'models',
        'results',
        'screenshots',
        'test_images'
    ]
    
    print("\n📁 Membuat struktur folder...")
    for folder in folders:
        os.makedirs(folder, exist_ok=True)
        print(f"   ✅ {folder}")
    
    print("\n✅ Struktur folder berhasil dibuat!")

if __name__ == '__main__':
    create_folder_structure()
    print_dataset_info()

"""
Script untuk convert dataset classification (folder 0-5) ke format YOLO detection
Karena tidak ada annotation, kita anggap seluruh gambar adalah objek (whole image detection)
"""

import os
import shutil
from pathlib import Path
import random

def convert_to_yolo_format(source_folder='data/dataset_fingers', output_folder='data'):
    """
    Convert classification dataset ke YOLO detection format
    Karena tidak ada bounding box, kita gunakan whole image sebagai bounding box
    """
    
    print("\n" + "=" * 70)
    print("🔄 CONVERTING CLASSIFICATION DATASET TO YOLO FORMAT")
    print("=" * 70 + "\n")
    
    # Paths
    source_path = Path(source_folder)
    images_train = Path(output_folder) / 'images' / 'train'
    images_val = Path(output_folder) / 'images' / 'val'
    labels_train = Path(output_folder) / 'labels' / 'train'
    labels_val = Path(output_folder) / 'labels' / 'val'
    
    # Create directories
    images_train.mkdir(parents=True, exist_ok=True)
    images_val.mkdir(parents=True, exist_ok=True)
    labels_train.mkdir(parents=True, exist_ok=True)
    labels_val.mkdir(parents=True, exist_ok=True)
    
    print("📁 Folder output sudah dibuat\n")
    
    # Get all classes (folder 0-5)
    classes = sorted([d for d in source_path.iterdir() if d.is_dir()])
    
    print(f"📊 Ditemukan {len(classes)} kelas:")
    for cls in classes:
        print(f"   - Kelas {cls.name}")
    
    print(f"\n⚙️  Split: 80% training, 20% validation\n")
    
    total_images = 0
    train_count = 0
    val_count = 0
    
    # Process each class
    for class_folder in classes:
        class_id = int(class_folder.name)  # 0, 1, 2, 3, 4, 5
        
        # Get all images in this class
        images = list(class_folder.glob('*.jpeg')) + list(class_folder.glob('*.jpg')) + list(class_folder.glob('*.png'))
        
        print(f"📸 Processing kelas {class_id}: {len(images)} gambar")
        
        # Shuffle for random split
        random.shuffle(images)
        
        # Split 80/20
        split_idx = int(len(images) * 0.8)
        train_images = images[:split_idx]
        val_images = images[split_idx:]
        
        # Process training images
        for img_path in train_images:
            # Copy image
            new_img_name = f"class{class_id}_{img_path.name}"
            shutil.copy(img_path, images_train / new_img_name)
            
            # Create label file (whole image bounding box)
            # Format YOLO: class_id x_center y_center width height (normalized 0-1)
            # Whole image = center at 0.5, 0.5, size 1.0, 1.0
            label_path = labels_train / f"{new_img_name.rsplit('.', 1)[0]}.txt"
            with open(label_path, 'w') as f:
                f.write(f"{class_id} 0.5 0.5 1.0 1.0\n")
            
            train_count += 1
        
        # Process validation images
        for img_path in val_images:
            # Copy image
            new_img_name = f"class{class_id}_{img_path.name}"
            shutil.copy(img_path, images_val / new_img_name)
            
            # Create label file
            label_path = labels_val / f"{new_img_name.rsplit('.', 1)[0]}.txt"
            with open(label_path, 'w') as f:
                f.write(f"{class_id} 0.5 0.5 1.0 1.0\n")
            
            val_count += 1
        
        total_images += len(images)
    
    print("\n" + "=" * 70)
    print("✅ CONVERSION COMPLETED!")
    print("=" * 70)
    print(f"\n📊 Summary:")
    print(f"   Total images: {total_images}")
    print(f"   Training: {train_count} images")
    print(f"   Validation: {val_count} images")
    print(f"   Classes: {len(classes)} (0-5)")
    
    print(f"\n📁 Output:")
    print(f"   Images (train): {images_train}")
    print(f"   Images (val): {images_val}")
    print(f"   Labels (train): {labels_train}")
    print(f"   Labels (val): {labels_val}")
    
    print(f"\n⚠️  CATATAN:")
    print(f"   Dataset ini menggunakan WHOLE IMAGE sebagai bounding box")
    print(f"   karena dataset asli tidak punya annotation.")
    print(f"   Untuk hasil lebih baik, sebaiknya annotate manual dengan LabelImg/Roboflow")
    
    print(f"\n✅ Ready untuk training!")
    print(f"   Jalankan: python train.py")
    print("=" * 70 + "\n")

def update_yaml():
    """
    Update dataset.yaml untuk 6 kelas (0-5)
    """
    yaml_content = """# Dataset configuration for Hand Gesture Detection (0-5)

# Paths (relative to this yaml file)
path: ../data  # dataset root directory
train: images/train  # training images
val: images/val  # validation images

# Number of classes
nc: 6

# Class names (0-5 fingers)
names:
  0: 'Zero'
  1: 'Satu'
  2: 'Dua'
  3: 'Tiga'
  4: 'Empat'
  5: 'Lima'
"""
    
    with open('data/dataset.yaml', 'w') as f:
        f.write(yaml_content)
    
    print("✅ dataset.yaml updated untuk 6 kelas (0-5)\n")

if __name__ == '__main__':
    # Set random seed untuk reproducibility
    random.seed(42)
    
    # Convert dataset
    convert_to_yolo_format()
    
    # Update YAML
    update_yaml()

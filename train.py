"""
Script untuk training model YOLOv8 pada dataset gestur tangan angka 1-10
"""

from ultralytics import YOLO
import torch
import os

def main():
    """
    Fungsi utama untuk training model YOLO
    """
    
    # Cek apakah CUDA tersedia
    device = 'cuda' if torch.cuda.is_available() else 'cpu'
    print(f"🖥️  Menggunakan device: {device}")
    
    # Load model YOLOv8 (pilih salah satu sesuai kebutuhan)
    # yolov8n.pt = nano (tercepat, paling ringan)
    # yolov8s.pt = small
    # yolov8m.pt = medium
    # yolov8l.pt = large
    # yolov8x.pt = extra large (paling akurat, paling berat)
    
    print("📦 Loading YOLOv8 model...")
    model = YOLO('yolov8n.pt')  # Menggunakan nano untuk kecepatan
    
    # Path ke dataset configuration
    data_yaml = './data/dataset.yaml'
    
    # Pastikan file dataset.yaml ada
    if not os.path.exists(data_yaml):
        print(f"❌ Error: File {data_yaml} tidak ditemukan!")
        print("⚠️  Pastikan Anda sudah membuat dataset dan file dataset.yaml")
        return
    
    # Training parameters
    print("\n🚀 Memulai training...")
    print("=" * 50)
    
    results = model.train(
        data=data_yaml,           # Path ke dataset configuration
        epochs=100,                # Jumlah epoch (sesuaikan dengan kebutuhan)
        imgsz=640,                # Ukuran gambar input
        batch=16,                 # Batch size (sesuaikan dengan VRAM)
        name='hand_gesture_model', # Nama experiment
        device=device,            # Device yang digunakan
        patience=20,              # Early stopping patience
        save=True,                # Simpan checkpoint
        save_period=10,           # Simpan setiap N epoch
        
        # Hyperparameters (optional, bisa di-tune)
        lr0=0.01,                 # Initial learning rate
        lrf=0.01,                 # Final learning rate
        momentum=0.937,           # SGD momentum
        weight_decay=0.0005,      # Optimizer weight decay
        warmup_epochs=3.0,        # Warmup epochs
        
        # Augmentation
        hsv_h=0.015,              # HSV-Hue augmentation
        hsv_s=0.7,                # HSV-Saturation augmentation
        hsv_v=0.4,                # HSV-Value augmentation
        degrees=10.0,             # Rotation degrees
        translate=0.1,            # Translation
        scale=0.5,                # Scale
        flipud=0.0,               # Flip up-down
        fliplr=0.5,               # Flip left-right
        
        # Visualization
        plots=True,               # Simpan plot
        verbose=True              # Verbose output
    )
    
    print("\n" + "=" * 50)
    print("✅ Training selesai!")
    print(f"📊 Hasil training tersimpan di: runs/detect/hand_gesture_model")
    print(f"🎯 Model terbaik: runs/detect/hand_gesture_model/weights/best.pt")
    
    # Validasi model
    print("\n🔍 Melakukan validasi model...")
    metrics = model.val()
    
    print("\n📈 Metrics:")
    print(f"   mAP50: {metrics.box.map50:.4f}")
    print(f"   mAP50-95: {metrics.box.map:.4f}")
    print(f"   Precision: {metrics.box.p.mean():.4f}")
    print(f"   Recall: {metrics.box.r.mean():.4f}")
    
    # Export model (optional)
    print("\n💾 Menyimpan model ke folder models/...")
    os.makedirs('models', exist_ok=True)
    
    # Copy best model
    import shutil
    best_model_path = 'runs/detect/hand_gesture_model/weights/best.pt'
    if os.path.exists(best_model_path):
        shutil.copy(best_model_path, 'models/hand_gesture_best.pt')
        print("✅ Model berhasil disimpan ke: models/hand_gesture_best.pt")

if __name__ == '__main__':
    main()

"""
Script untuk deteksi gestur tangan dari gambar/foto
"""

from ultralytics import YOLO
import cv2
import os
import sys

def detect_image(model_path, image_path, confidence=0.5, save=True):
    """
    Deteksi gestur tangan dari gambar
    
    Args:
        model_path: Path ke model YOLO
        image_path: Path ke gambar input
        confidence: Confidence threshold
        save: Simpan hasil deteksi
    """
    
    # Cek apakah model ada
    if not os.path.exists(model_path):
        print(f"❌ Error: Model tidak ditemukan di {model_path}")
        return
    
    # Cek apakah gambar ada
    if not os.path.exists(image_path):
        print(f"❌ Error: Gambar tidak ditemukan di {image_path}")
        return
    
    # Load model
    print("📦 Loading model...")
    model = YOLO(model_path)
    
    # Load gambar
    print(f"📷 Loading gambar: {image_path}")
    image = cv2.imread(image_path)
    
    if image is None:
        print("❌ Error: Tidak dapat membaca gambar!")
        return
    
    # Deteksi dengan YOLO
    print("🔍 Melakukan deteksi...")
    results = model(image, conf=confidence, verbose=False)
    
    # Annotate image
    annotated_image = results[0].plot()
    
    # Tampilkan hasil
    print("\n" + "=" * 60)
    print("📊 Hasil Deteksi:")
    print("=" * 60)
    
    detections = results[0].boxes
    if len(detections) > 0:
        for i, box in enumerate(detections):
            class_id = int(box.cls[0])
            confidence_score = float(box.conf[0])
            class_name = model.names[class_id]
            
            print(f"   {i+1}. {class_name} - Confidence: {confidence_score:.2%}")
    else:
        print("   ❌ Tidak ada gestur yang terdeteksi")
    
    print("=" * 60 + "\n")
    
    # Simpan hasil (optional)
    if save:
        output_dir = 'results'
        os.makedirs(output_dir, exist_ok=True)
        
        base_name = os.path.basename(image_path)
        name, ext = os.path.splitext(base_name)
        output_path = os.path.join(output_dir, f"{name}_detected{ext}")
        
        cv2.imwrite(output_path, annotated_image)
        print(f"💾 Hasil disimpan: {output_path}")
    
    # Tampilkan gambar
    print("👁️  Tekan tombol apa saja untuk menutup preview...")
    cv2.imshow('Hasil Deteksi', annotated_image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

def main():
    """
    Fungsi utama
    """
    
    # Default paths
    model_path = 'models/hand_gesture_best.pt'
    
    # Cek argument command line
    if len(sys.argv) < 2:
        print("❌ Usage: python detect_image.py <path_to_image>")
        print("💡 Contoh: python detect_image.py test_images/gesture_1.jpg")
        return
    
    image_path = sys.argv[1]
    
    # Optional: confidence threshold dari command line
    confidence = 0.5
    if len(sys.argv) >= 3:
        try:
            confidence = float(sys.argv[2])
        except:
            print("⚠️  Confidence threshold tidak valid, menggunakan default: 0.5")
    
    # Jalankan deteksi
    detect_image(model_path, image_path, confidence)

if __name__ == '__main__':
    main()

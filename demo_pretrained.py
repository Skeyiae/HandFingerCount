"""
Script demo menggunakan YOLOv8 pretrained (untuk testing tanpa training)
Ini hanya demo deteksi objek umum, bukan gestur tangan
"""

from ultralytics import YOLO
import cv2

def demo_pretrained():
    """
    Demo YOLO pretrained model untuk deteksi objek umum
    Berguna untuk memastikan instalasi bekerja dengan baik
    """
    
    print("\n" + "=" * 70)
    print("🎬 DEMO YOLOV8 PRETRAINED MODEL")
    print("=" * 70)
    print("ℹ️  Ini adalah demo deteksi objek umum (bukan gestur tangan)")
    print("   Untuk deteksi gestur, Anda perlu training model terlebih dahulu")
    print("=" * 70 + "\n")
    
    # Load pretrained COCO model
    print("📦 Loading YOLOv8 pretrained model...")
    model = YOLO('yolov8n.pt')
    
    print("✅ Model loaded!")
    print("📷 Membuka webcam...")
    
    # Buka webcam
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print("❌ Error: Tidak dapat membuka webcam!")
        return
    
    print("\n" + "=" * 60)
    print("✅ Demo YOLO Aktif!")
    print("=" * 60)
    print("📌 Model ini dapat mendeteksi 80 objek umum:")
    print("   person, car, chair, bottle, cup, keyboard, mouse, dll")
    print("\n📌 Instruksi:")
    print("   - Tunjukkan objek ke kamera")
    print("   - Tekan 'q' untuk keluar")
    print("=" * 60 + "\n")
    
    while True:
        ret, frame = cap.read()
        
        if not ret:
            break
        
        # Flip untuk mirror effect
        frame = cv2.flip(frame, 1)
        
        # Deteksi dengan YOLO
        results = model(frame, conf=0.5, verbose=False)
        
        # Annotate frame
        annotated_frame = results[0].plot()
        
        # Tambahkan header
        cv2.rectangle(annotated_frame, (0, 0), (annotated_frame.shape[1], 50), (0, 0, 0), -1)
        cv2.putText(annotated_frame, "YOLO Demo - Pretrained Model", 
                    (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)
        
        # Tampilkan
        cv2.imshow('YOLO Demo', annotated_frame)
        
        # Tekan 'q' untuk keluar
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    
    cap.release()
    cv2.destroyAllWindows()
    
    print("\n✅ Demo selesai!")
    print("💡 Untuk deteksi gestur tangan, jalankan:")
    print("   1. Siapkan dataset")
    print("   2. python train.py")
    print("   3. python detect.py")

if __name__ == '__main__':
    demo_pretrained()

"""
Script untuk deteksi gestur tangan real-time menggunakan webcam
"""

from ultralytics import YOLO
import cv2
import os

def main():
    """
    Fungsi utama untuk deteksi real-time
    """
    
    # Path ke model yang sudah dilatih
    model_path = 'models/hand_gesture_best.pt'
    
    # Cek apakah model ada
    if not os.path.exists(model_path):
        print(f"❌ Error: Model tidak ditemukan di {model_path}")
        print("⚠️  Silakan training model terlebih dahulu dengan menjalankan train.py")
        print("💡 Atau gunakan model dari runs/detect/hand_gesture_model/weights/best.pt")
        
        # Coba cari model di runs
        alternative_path = 'runs/detect/hand_gesture_model/weights/best.pt'
        if os.path.exists(alternative_path):
            print(f"✅ Menggunakan model dari: {alternative_path}")
            model_path = alternative_path
        else:
            return
    
    # Load model
    print("📦 Loading model...")
    model = YOLO(model_path)
    
    # Confidence threshold
    confidence_threshold = 0.5
    
    # Buka webcam (0 = default camera)
    print("📷 Membuka webcam...")
    cap = cv2.VideoCapture(0)
    
    # Set resolusi webcam (optional)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
    
    if not cap.isOpened():
        print("❌ Error: Tidak dapat membuka webcam!")
        return
    
    print("\n" + "=" * 60)
    print("✅ Deteksi Gestur Tangan Aktif!")
    print("=" * 60)
    print("📌 Instruksi:")
    print("   - Tunjukkan gestur angka 1-10 ke kamera")
    print("   - Tekan 'q' untuk keluar")
    print("   - Tekan 's' untuk screenshot")
    print("   - Tekan '+' untuk naikkan confidence threshold")
    print("   - Tekan '-' untuk turunkan confidence threshold")
    print("=" * 60 + "\n")
    
    # Counter untuk screenshot
    screenshot_count = 0
    
    # Class names (sesuai dengan dataset.yaml)
    class_names = ['Satu', 'Dua', 'Tiga', 'Empat', 'Lima', 
                   'Enam', 'Tujuh', 'Delapan', 'Sembilan', 'Sepuluh']
    
    while True:
        # Baca frame dari webcam
        ret, frame = cap.read()
        
        if not ret:
            print("❌ Error: Tidak dapat membaca frame dari webcam!")
            break
        
        # Flip frame untuk mirror effect
        frame = cv2.flip(frame, 1)
        
        # Deteksi dengan YOLO
        results = model(frame, conf=confidence_threshold, verbose=False)
        
        # Annotate frame dengan hasil deteksi
        annotated_frame = results[0].plot()
        
        # Tambahkan informasi tambahan di frame
        # Header background
        cv2.rectangle(annotated_frame, (0, 0), (annotated_frame.shape[1], 60), (0, 0, 0), -1)
        
        # Judul
        cv2.putText(annotated_frame, "Deteksi Gestur Tangan Angka 1-10", 
                    (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)
        
        # Confidence threshold info
        cv2.putText(annotated_frame, f"Confidence: {confidence_threshold:.2f}", 
                    (10, 55), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 0), 1)
        
        # FPS counter (optional)
        # Hitung deteksi yang ditemukan
        detections = results[0].boxes
        num_detections = len(detections)
        
        cv2.putText(annotated_frame, f"Deteksi: {num_detections}", 
                    (annotated_frame.shape[1] - 150, 55), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1)
        
        # Tampilkan frame
        cv2.imshow('Deteksi Gestur Tangan YOLO', annotated_frame)
        
        # Handle keyboard input
        key = cv2.waitKey(1) & 0xFF
        
        # Tekan 'q' untuk keluar
        if key == ord('q'):
            print("\n👋 Menutup aplikasi...")
            break
        
        # Tekan 's' untuk screenshot
        elif key == ord('s'):
            screenshot_count += 1
            os.makedirs('screenshots', exist_ok=True)
            filename = f'screenshots/gesture_{screenshot_count}.jpg'
            cv2.imwrite(filename, annotated_frame)
            print(f"📸 Screenshot disimpan: {filename}")
        
        # Tekan '+' untuk naikkan confidence threshold
        elif key == ord('+') or key == ord('='):
            confidence_threshold = min(0.95, confidence_threshold + 0.05)
            print(f"🔼 Confidence threshold: {confidence_threshold:.2f}")
        
        # Tekan '-' untuk turunkan confidence threshold
        elif key == ord('-') or key == ord('_'):
            confidence_threshold = max(0.05, confidence_threshold - 0.05)
            print(f"🔽 Confidence threshold: {confidence_threshold:.2f}")
    
    # Release resources
    cap.release()
    cv2.destroyAllWindows()
    print("✅ Aplikasi ditutup dengan sukses!")

if __name__ == '__main__':
    main()

"""
Script helper untuk mengumpulkan data gestur dari webcam
Berguna untuk membuat dataset sendiri dengan cepat
"""

import cv2
import os
from datetime import datetime

def collect_gestures():
    """
    Collect gesture images dari webcam
    """
    
    print("\n" + "=" * 70)
    print("📸 DATA COLLECTION TOOL")
    print("=" * 70)
    print("\nℹ️  Tool ini membantu Anda mengumpulkan gambar gestur untuk training")
    print("=" * 70 + "\n")
    
    # Setup
    gestures = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '10']
    
    print("📌 Gestur yang akan dikumpulkan:")
    for i, g in enumerate(gestures, 1):
        print(f"   {i}. Angka {g}")
    
    print("\n" + "=" * 70)
    
    # Pilih gestur
    print("\n🎯 Pilih gestur yang ingin dikumpulkan (1-10):")
    choice = input("   Masukkan nomor (atau 'all' untuk semua): ").strip()
    
    if choice.lower() == 'all':
        selected_gestures = gestures
    else:
        try:
            idx = int(choice) - 1
            if 0 <= idx < len(gestures):
                selected_gestures = [gestures[idx]]
            else:
                print("❌ Nomor tidak valid!")
                return
        except:
            print("❌ Input tidak valid!")
            return
    
    # Jumlah gambar per gestur
    print("\n📊 Berapa gambar per gestur? (Recommended: 150-200)")
    num_images = input("   Jumlah: ").strip()
    
    try:
        num_images = int(num_images)
    except:
        print("❌ Input tidak valid! Menggunakan default: 100")
        num_images = 100
    
    # Buka webcam
    print("\n📷 Membuka webcam...")
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print("❌ Error: Tidak dapat membuka webcam!")
        return
    
    print("✅ Webcam siap!")
    
    # Collect untuk setiap gestur
    for gesture in selected_gestures:
        print("\n" + "=" * 70)
        print(f"🖐️  GESTUR: Angka {gesture}")
        print("=" * 70)
        print(f"📸 Target: {num_images} gambar")
        print("\nℹ️  Instruksi:")
        print("   1. Tunjukkan gestur angka {} ke kamera".format(gesture))
        print("   2. Tekan SPACE untuk capture")
        print("   3. Tekan 'n' untuk next gesture")
        print("   4. Tekan 'q' untuk quit")
        print("\n💡 Tips:")
        print("   - Variasikan posisi tangan (kiri, tengah, kanan)")
        print("   - Variasikan jarak (dekat, sedang, jauh)")
        print("   - Variasikan orientasi (lurus, miring)")
        print("   - Ubah pencahayaan jika bisa")
        
        input("\n👉 Tekan ENTER untuk mulai collecting gestur {}...".format(gesture))
        
        # Buat folder
        folder = f'data/images/raw/gesture_{gesture}'
        os.makedirs(folder, exist_ok=True)
        
        count = 0
        
        while count < num_images:
            ret, frame = cap.read()
            
            if not ret:
                break
            
            # Flip untuk mirror
            frame = cv2.flip(frame, 1)
            
            # Overlay info
            display_frame = frame.copy()
            
            # Header
            cv2.rectangle(display_frame, (0, 0), (display_frame.shape[1], 80), (0, 0, 0), -1)
            cv2.putText(display_frame, f"Gestur: Angka {gesture}", 
                        (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)
            cv2.putText(display_frame, f"Progress: {count}/{num_images}", 
                        (10, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
            
            # Guide box
            h, w = display_frame.shape[:2]
            box_size = 400
            x1 = (w - box_size) // 2
            y1 = (h - box_size) // 2
            x2 = x1 + box_size
            y2 = y1 + box_size
            cv2.rectangle(display_frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
            cv2.putText(display_frame, "Posisikan tangan di dalam kotak", 
                        (x1, y1-10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
            
            cv2.imshow('Data Collection', display_frame)
            
            key = cv2.waitKey(1) & 0xFF
            
            # SPACE untuk capture
            if key == ord(' '):
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
                filename = f'{folder}/img_{count:04d}_{timestamp}.jpg'
                cv2.imwrite(filename, frame)
                count += 1
                print(f"   📸 Captured {count}/{num_images}: {filename}")
            
            # 'n' untuk next gesture
            elif key == ord('n'):
                print(f"\n⏭️  Skipping ke gestur berikutnya...")
                break
            
            # 'q' untuk quit
            elif key == ord('q'):
                print(f"\n❌ Collection dibatalkan")
                cap.release()
                cv2.destroyAllWindows()
                return
        
        print(f"\n✅ Selesai collecting gestur angka {gesture}!")
        print(f"📁 Tersimpan di: {folder}")
    
    cap.release()
    cv2.destroyAllWindows()
    
    print("\n" + "=" * 70)
    print("🎉 DATA COLLECTION SELESAI!")
    print("=" * 70)
    print("\n📊 Summary:")
    for gesture in selected_gestures:
        folder = f'data/images/raw/gesture_{gesture}'
        if os.path.exists(folder):
            count = len([f for f in os.listdir(folder) if f.endswith('.jpg')])
            print(f"   Angka {gesture}: {count} gambar")
    
    print("\n📝 Langkah selanjutnya:")
    print("   1. Annotate gambar menggunakan LabelImg atau Roboflow")
    print("   2. Export dalam format YOLO")
    print("   3. Pindahkan ke data/images/train dan data/labels/train")
    print("   4. Jalankan: python train.py")
    print("\n" + "=" * 70 + "\n")

if __name__ == '__main__':
    collect_gestures()

"""
Script untuk validasi model dan melihat performa detail
"""

from ultralytics import YOLO
import os
import sys

def validate_model(model_path='models/hand_gesture_best.pt'):
    """
    Validasi model dan tampilkan metrics detail
    """
    
    print("\n" + "=" * 70)
    print("📊 VALIDASI MODEL")
    print("=" * 70 + "\n")
    
    # Cek model
    if not os.path.exists(model_path):
        print(f"❌ Model tidak ditemukan: {model_path}")
        
        # Coba cari di runs
        alt_path = 'runs/detect/hand_gesture_model/weights/best.pt'
        if os.path.exists(alt_path):
            print(f"✅ Menggunakan: {alt_path}")
            model_path = alt_path
        else:
            print("💡 Training model terlebih dahulu: python train.py")
            return
    
    # Load model
    print(f"📦 Loading model: {model_path}")
    model = YOLO(model_path)
    
    # Validasi
    print("🔍 Melakukan validasi...\n")
    metrics = model.val(verbose=True)
    
    # Tampilkan hasil
    print("\n" + "=" * 70)
    print("📈 HASIL VALIDASI")
    print("=" * 70)
    
    print(f"\n🎯 Overall Metrics:")
    print(f"   mAP50     : {metrics.box.map50:.4f} (Target: > 0.80)")
    print(f"   mAP50-95  : {metrics.box.map:.4f} (Target: > 0.60)")
    print(f"   Precision : {metrics.box.p.mean():.4f} (Target: > 0.85)")
    print(f"   Recall    : {metrics.box.r.mean():.4f} (Target: > 0.80)")
    print(f"   F1-Score  : {2 * (metrics.box.p.mean() * metrics.box.r.mean()) / (metrics.box.p.mean() + metrics.box.r.mean()):.4f}")
    
    # Interpretasi
    print(f"\n💡 Interpretasi:")
    
    if metrics.box.map50 > 0.80:
        print("   ✅ Model sangat baik untuk aplikasi real-time!")
    elif metrics.box.map50 > 0.60:
        print("   ⚠️  Model cukup baik, tapi bisa ditingkatkan")
    else:
        print("   ❌ Model perlu improvement")
        print("      - Tambah data training")
        print("      - Training lebih lama")
        print("      - Gunakan model lebih besar")
    
    # Per-class metrics
    print(f"\n📊 Per-Class Performance:")
    print(f"{'Class':<12} {'Precision':>10} {'Recall':>10} {'mAP50':>10}")
    print("-" * 70)
    
    class_names = ['Satu', 'Dua', 'Tiga', 'Empat', 'Lima', 
                   'Enam', 'Tujuh', 'Delapan', 'Sembilan', 'Sepuluh']
    
    for i, name in enumerate(class_names):
        if i < len(metrics.box.p):
            precision = metrics.box.p[i]
            recall = metrics.box.r[i]
            map50 = metrics.box.map50[i] if hasattr(metrics.box, 'map50') else 0
            print(f"{name:<12} {precision:>10.4f} {recall:>10.4f} {map50:>10.4f}")
    
    print("\n" + "=" * 70)
    print("✅ Validasi selesai!")
    print("=" * 70 + "\n")
    
    # Confusion matrix
    print("📊 Confusion matrix dan plots tersimpan di:")
    print("   runs/detect/val/")

def main():
    model_path = 'models/hand_gesture_best.pt'
    
    if len(sys.argv) > 1:
        model_path = sys.argv[1]
    
    validate_model(model_path)

if __name__ == '__main__':
    main()

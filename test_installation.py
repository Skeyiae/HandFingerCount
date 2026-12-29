"""
Script untuk test instalasi dan dependencies
"""

import sys

def test_dependencies():
    """
    Test semua dependencies yang diperlukan
    """
    
    print("\n" + "=" * 70)
    print("🧪 TESTING INSTALASI DEPENDENCIES")
    print("=" * 70 + "\n")
    
    dependencies = {
        'ultralytics': 'YOLO Library',
        'cv2': 'OpenCV',
        'torch': 'PyTorch',
        'torchvision': 'TorchVision',
        'numpy': 'NumPy',
        'PIL': 'Pillow',
        'matplotlib': 'Matplotlib',
        'pandas': 'Pandas',
        'yaml': 'PyYAML'
    }
    
    success_count = 0
    failed_modules = []
    
    for module, name in dependencies.items():
        try:
            __import__(module)
            print(f"✅ {name:20s} - OK")
            success_count += 1
        except ImportError:
            print(f"❌ {name:20s} - NOT INSTALLED")
            failed_modules.append(name)
    
    print("\n" + "-" * 70)
    print(f"📊 Hasil: {success_count}/{len(dependencies)} dependencies terinstal")
    print("-" * 70)
    
    if failed_modules:
        print("\n⚠️  Dependencies yang belum terinstal:")
        for module in failed_modules:
            print(f"   - {module}")
        print("\n💡 Jalankan: pip install -r requirements.txt")
    else:
        print("\n🎉 Semua dependencies terinstal dengan baik!")
        
        # Test YOLO
        print("\n" + "=" * 70)
        print("🔍 Testing YOLO Model Download...")
        print("=" * 70 + "\n")
        
        try:
            from ultralytics import YOLO
            print("📦 Downloading YOLOv8 model (hanya sekali)...")
            model = YOLO('yolov8n.pt')
            print("✅ YOLOv8 model berhasil di-download!")
            
            # Test inference
            print("\n🧪 Testing inference...")
            import numpy as np
            test_image = np.zeros((640, 640, 3), dtype=np.uint8)
            results = model(test_image, verbose=False)
            print("✅ Inference test berhasil!")
            
        except Exception as e:
            print(f"❌ Error testing YOLO: {e}")
        
        # Check CUDA
        print("\n" + "=" * 70)
        print("🖥️  Checking GPU/CUDA Support...")
        print("=" * 70 + "\n")
        
        try:
            import torch
            if torch.cuda.is_available():
                print(f"✅ CUDA tersedia!")
                print(f"   GPU: {torch.cuda.get_device_name(0)}")
                print(f"   CUDA Version: {torch.version.cuda}")
                print(f"   PyTorch Version: {torch.__version__}")
            else:
                print("⚠️  CUDA tidak tersedia - akan menggunakan CPU")
                print("💡 Training akan lebih lambat tanpa GPU")
        except:
            pass
    
    print("\n" + "=" * 70)
    print("✅ Testing selesai!")
    print("=" * 70 + "\n")
    
    return len(failed_modules) == 0

if __name__ == '__main__':
    success = test_dependencies()
    sys.exit(0 if success else 1)

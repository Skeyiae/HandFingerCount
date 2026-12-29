# 🌐 PANDUAN WEB TESTING

## 🎯 Metode Pengujian Model

Ada beberapa cara untuk testing model YOLO:

### 1️⃣ Desktop Application (Basic)
```bash
python detect.py              # Real-time webcam
python detect_image.py img.jpg # Gambar statis
python validate.py            # Metrics validation
```
✅ Paling simpel
✅ Cocok untuk development & testing cepat
❌ Tidak bisa remote access

---

### 2️⃣ Web Application (Recommended) ⭐
```bash
python app.py
# Buka browser: http://localhost:5000
```
✅ User-friendly interface
✅ Bisa diakses dari browser
✅ Upload gambar atau webcam
✅ Adjust confidence real-time
✅ Cocok untuk demo & presentasi

---

### 3️⃣ REST API (Advanced)
Untuk integrasi dengan aplikasi lain
```bash
# Ada contoh di EXAMPLES.md
```

---

## 🚀 Cara Menggunakan Web Interface

### Step 1: Install Dependencies
```bash
pip install flask
# Atau install semua:
pip install -r requirements.txt
```

### Step 2: Jalankan Web Server
```bash
python app.py
```

Output:
```
🚀 STARTING HAND GESTURE DETECTION WEB APP
===============================================================
📦 Loading model: models/hand_gesture_best.pt
✅ Model loaded successfully!

📍 Server Information:
   URL: http://localhost:5000
   URL: http://127.0.0.1:5000

✅ Server ready! Buka browser dan kunjungi:
   👉 http://localhost:5000
===============================================================
```

### Step 3: Buka Browser
Buka salah satu URL:
- `http://localhost:5000`
- `http://127.0.0.1:5000`

### Step 4: Testing

**Mode 1: Webcam Real-time**
1. Klik tab "📹 Webcam"
2. Izinkan akses webcam
3. Tunjukkan gestur ke kamera
4. Adjust confidence slider (0.1 - 0.95)
5. Lihat hasil deteksi real-time

**Mode 2: Upload Gambar**
1. Klik tab "📤 Upload Gambar"
2. Drag & drop atau klik untuk pilih gambar
3. Tunggu proses (1-2 detik)
4. Lihat hasil deteksi & confidence score

---

## 📱 Fitur Web Interface

### ✨ Features:
- ✅ **Real-time webcam stream** dengan deteksi langsung
- ✅ **Upload & test gambar** (JPG, PNG, JPEG)
- ✅ **Adjustable confidence threshold** (slider)
- ✅ **Visual results** dengan bounding box & labels
- ✅ **Detection details** (gesture name, confidence)
- ✅ **Responsive design** (desktop & mobile)
- ✅ **Drag & drop** untuk upload
- ✅ **Status indicator** (model loaded/not loaded)

### 🎨 UI Components:
- Tab navigation (Webcam / Upload)
- Live video stream
- Confidence slider dengan real-time update
- Upload area dengan drag & drop
- Detection results display
- Loading spinner
- Beautiful gradient design

---

## 🔧 Customization

### Ubah Port
Edit `app.py` line terakhir:
```python
app.run(debug=True, host='0.0.0.0', port=8080)  # Ganti 5000 ke 8080
```

### Ubah Theme
Edit `templates/index.html` di bagian `<style>`:
```css
background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
/* Ganti dengan warna favorit */
```

### Tambah Fitur
Lihat `app.py` untuk add endpoints atau modify logic

---

## 🌐 Deploy ke Production

### Opsi 1: Heroku
```bash
# Buat Procfile
echo "web: python app.py" > Procfile

# Deploy
git push heroku main
```

### Opsi 2: Railway
1. Connect GitHub repo
2. Auto-deploy

### Opsi 3: AWS / GCP
- Deploy ke EC2 / Compute Engine
- Setup Nginx reverse proxy
- SSL certificate

### Opsi 4: Local Network
```python
# Di app.py, ubah:
app.run(host='0.0.0.0', port=5000)

# Akses dari device lain di network:
# http://[YOUR_IP]:5000
```

---

## 📊 Perbandingan Metode Testing

| Metode | Kelebihan | Kekurangan | Use Case |
|--------|-----------|------------|----------|
| **Desktop App** | Simpel, cepat | Local only | Development |
| **Web Interface** | User-friendly, demo-able | Need server | Demo, Testing |
| **REST API** | Scalable, integrable | Need coding | Production |
| **Mobile App** | Portable | Need development | End-user |

---

## 💡 Tips

### Untuk Demo/Presentasi:
✅ Gunakan **Web Interface** (app.py)
- Lebih professional
- Interactive
- Easy to show

### Untuk Development:
✅ Gunakan **Desktop App** (detect.py)
- Faster iteration
- Direct feedback

### Untuk Production:
✅ Gunakan **REST API** + Database
- Scalable
- Monitoring
- Logging

---

## 🐛 Troubleshooting Web

### Error: Address already in use
```bash
# Port 5000 dipakai aplikasi lain
# Solusi 1: Ganti port di app.py
# Solusi 2: Kill process
netstat -ano | findstr :5000
taskkill /PID [PID_NUMBER] /F
```

### Webcam tidak muncul
- Check camera permission di browser
- Pastikan camera tidak dipakai aplikasi lain
- Try different browser (Chrome recommended)

### Model not loaded
```bash
# Training model dulu
python train.py

# Atau copy dari runs
copy runs\detect\hand_gesture_model\weights\best.pt models\hand_gesture_best.pt
```

### Slow inference
- Reduce image resolution
- Use smaller model (yolov8n)
- Use GPU if available

---

## 🎓 Tutorial Video Demo

Untuk membuat video demo:
1. Screen record web interface
2. Tunjukkan kedua mode (webcam + upload)
3. Demo adjust confidence
4. Show results

Tools:
- OBS Studio (free)
- ShareX (Windows)
- QuickTime (Mac)

---

## 📝 Dokumentasi API

### Endpoints:

**GET /**
- Homepage dengan UI

**GET /video_feed**
- Stream webcam dengan detection
- Returns: multipart/x-mixed-replace stream

**POST /upload**
- Upload gambar untuk detection
- Body: multipart/form-data dengan 'file'
- Returns: JSON dengan image base64 & detections

**POST /set_confidence**
- Set confidence threshold
- Body: `{"confidence": 0.7}`
- Returns: JSON confirmation

**GET /status**
- Check app status
- Returns: `{"model_loaded": true, "confidence": 0.5}`

---

## 🚀 Next Steps

Setelah web testing sukses:

1. **Add features:**
   - Save detection history
   - Export results to CSV
   - Multi-camera support
   - Gesture statistics

2. **Improve UX:**
   - Dark mode
   - Keyboard shortcuts
   - Touch gestures (mobile)

3. **Production ready:**
   - Add authentication
   - Database integration
   - Monitoring & logging
   - Rate limiting

---

## 📚 Related Files

- `app.py` - Flask application
- `templates/index.html` - Web interface
- `EXAMPLES.md` - Code examples (REST API)
- `TROUBLESHOOTING.md` - Error solutions

---

**Selamat testing! 🎉**

Web interface memudahkan demo dan sharing hasil ke orang lain!

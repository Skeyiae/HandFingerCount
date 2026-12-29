"""
Web Application untuk testing Hand Gesture Detection
Menggunakan Flask + Real-time Webcam Stream + MediaPipe Hand Filter
"""

from flask import Flask, render_template, Response, jsonify, request
from ultralytics import YOLO
import cv2
import numpy as np
import base64
import os
import mediapipe as mp
from mediapipe.tasks import python as mp_python
from mediapipe.tasks.python import vision as mp_vision
from datetime import datetime
import urllib.request

app = Flask(__name__)

# Global variables
model = None
camera = None
confidence_threshold = 0.5

# Download MediaPipe Hand Landmarker model jika belum ada
_mp_model_path = 'hand_landmarker.task'
if not os.path.exists(_mp_model_path):
    print("📥 Downloading MediaPipe hand landmarker model...")
    urllib.request.urlretrieve(
        'https://storage.googleapis.com/mediapipe-models/hand_landmarker/hand_landmarker/float16/1/hand_landmarker.task',
        _mp_model_path
    )
    print("✅ MediaPipe model downloaded!")

# Setup MediaPipe Hand Landmarker
_base_options = mp_python.BaseOptions(model_asset_path=_mp_model_path)
_options = mp_vision.HandLandmarkerOptions(
    base_options=_base_options,
    num_hands=2,
    min_hand_detection_confidence=0.5,
    min_hand_presence_confidence=0.5,
    min_tracking_confidence=0.5
)
hands_detector = mp_vision.HandLandmarker.create_from_options(_options)

# Class names (sesuai dengan dataset 0-5)
class_names = {
    0: 'Zero',
    1: 'Satu',
    2: 'Dua',
    3: 'Tiga',
    4: 'Empat',
    5: 'Lima'
}

def load_model():
    """Load YOLO model"""
    global model
    
    model_path = 'models/hand_gesture_best.pt'
    
    if not os.path.exists(model_path):
        alt_path = 'runs/detect/hand_gesture_model/weights/best.pt'
        if os.path.exists(alt_path):
            model_path = alt_path
        else:
            print("⚠️  Model tidak ditemukan! Gunakan demo mode.")
            return None
    
    print(f"📦 Loading model: {model_path}")
    model = YOLO(model_path)
    print("✅ Model loaded successfully!")
    return model

def get_hand_bboxes(frame):
    """Gunakan MediaPipe untuk deteksi area tangan saja"""
    h, w = frame.shape[:2]
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)
    results = hands_detector.detect(mp_image)
    
    bboxes = []
    if results.hand_landmarks:
        for hand_landmarks in results.hand_landmarks:
            x_coords = [lm.x for lm in hand_landmarks]
            y_coords = [lm.y for lm in hand_landmarks]
            
            # Tambah padding 15% di sekitar tangan
            pad = 0.15
            x1 = max(0, int((min(x_coords) - pad) * w))
            y1 = max(0, int((min(y_coords) - pad) * h))
            x2 = min(w, int((max(x_coords) + pad) * w))
            y2 = min(h, int((max(y_coords) + pad) * h))
            
            bboxes.append((x1, y1, x2, y2))
    
    return bboxes, results

def generate_frames():
    """Generate video frames untuk streaming"""
    global camera, model, confidence_threshold
    
    camera = cv2.VideoCapture(0)
    
    while True:
        success, frame = camera.read()
        if not success:
            break
        
        # Flip untuk mirror effect
        frame = cv2.flip(frame, 1)
        
        # Deteksi area tangan dengan MediaPipe dulu
        hand_bboxes, mp_results = get_hand_bboxes(frame)
        
        if model is not None:
            if hand_bboxes:
                # Hanya proses area tangan yang terdeteksi MediaPipe
                for (x1, y1, x2, y2) in hand_bboxes:
                    hand_crop = frame[y1:y2, x1:x2]
                    if hand_crop.size == 0:
                        continue
                    
                    # YOLO hanya pada crop area tangan
                    results = model(hand_crop, conf=confidence_threshold, verbose=False)
                    
                    for box in results[0].boxes:
                        class_id = int(box.cls[0])
                        confidence = float(box.conf[0])
                        label = f"{class_names.get(class_id, 'Unknown')} {confidence:.0%}"
                        
                        # Konversi koordinat crop kembali ke frame asli
                        bx1, by1, bx2, by2 = box.xyxy[0].tolist()
                        bx1, by1, bx2, by2 = int(bx1+x1), int(by1+y1), int(bx2+x1), int(by2+y1)
                        
                        cv2.rectangle(frame, (bx1, by1), (bx2, by2), (0, 255, 0), 2)
                        cv2.putText(frame, label, (bx1, by1 - 10),
                                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
                    
                    # Gambar kotak area tangan dari MediaPipe (biru)
                    cv2.rectangle(frame, (x1, y1), (x2, y2), (255, 100, 0), 1)
            else:
                # Tidak ada tangan terdeteksi
                cv2.putText(frame, "Tidak ada tangan terdeteksi",
                           (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 100, 255), 2)
        else:
            cv2.putText(frame, "Model belum tersedia - Training dulu!",
                       (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
        
        # Encode frame ke JPEG
        ret, buffer = cv2.imencode('.jpg', frame)
        frame = buffer.tobytes()
        
        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')

@app.route('/')
def index():
    """Homepage"""
    return render_template('index.html')

@app.route('/video_feed')
def video_feed():
    """Route untuk video streaming"""
    return Response(generate_frames(),
                   mimetype='multipart/x-mixed-replace; boundary=frame')

@app.route('/upload', methods=['POST'])
def upload_image():
    """Upload gambar untuk deteksi"""
    global model, confidence_threshold
    
    if 'file' not in request.files:
        return jsonify({'error': 'No file uploaded'}), 400
    
    file = request.files['file']
    
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    image_bytes = file.read()
    nparr = np.frombuffer(image_bytes, np.uint8)
    image = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
    
    if model is None:
        return jsonify({'error': 'Model not loaded'}), 500
    
    # Filter pakai MediaPipe dulu
    hand_bboxes, _ = get_hand_bboxes(image)
    
    detections = []
    annotated = image.copy()
    
    if hand_bboxes:
        for (x1, y1, x2, y2) in hand_bboxes:
            hand_crop = image[y1:y2, x1:x2]
            if hand_crop.size == 0:
                continue
            
            results = model(hand_crop, conf=confidence_threshold, verbose=False)
            
            for box in results[0].boxes:
                class_id = int(box.cls[0])
                confidence = float(box.conf[0])
                bx1, by1, bx2, by2 = box.xyxy[0].tolist()
                bx1, by1, bx2, by2 = int(bx1+x1), int(by1+y1), int(bx2+x1), int(by2+y1)
                
                label = f"{class_names.get(class_id, 'Unknown')} {confidence:.0%}"
                cv2.rectangle(annotated, (bx1, by1), (bx2, by2), (0, 255, 0), 2)
                cv2.putText(annotated, label, (bx1, by1 - 10),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
                
                detections.append({
                    'gesture': class_names.get(class_id, 'Unknown'),
                    'confidence': f"{confidence:.2%}",
                    'bbox': [bx1, by1, bx2, by2]
                })
    
    ret, buffer = cv2.imencode('.jpg', annotated)
    img_base64 = base64.b64encode(buffer).decode('utf-8')
    
    return jsonify({
        'success': True,
        'image': img_base64,
        'detections': detections,
        'num_detections': len(detections)
    })

@app.route('/set_confidence', methods=['POST'])
def set_confidence():
    """Set confidence threshold"""
    global confidence_threshold
    
    data = request.get_json()
    new_conf = float(data.get('confidence', 0.5))
    
    if 0 < new_conf <= 1:
        confidence_threshold = new_conf
        return jsonify({'success': True, 'confidence': confidence_threshold})
    
    return jsonify({'error': 'Invalid confidence value'}), 400

@app.route('/stop_camera', methods=['POST'])
def stop_camera():
    """Stop camera"""
    global camera
    
    if camera is not None:
        camera.release()
        camera = None
    
    return jsonify({'success': True})

@app.route('/status')
def status():
    """Get application status"""
    return jsonify({
        'model_loaded': model is not None,
        'confidence': confidence_threshold,
        'camera_active': camera is not None
    })

if __name__ == '__main__':
    print("\n" + "=" * 60)
    print("🚀 STARTING HAND GESTURE DETECTION WEB APP")
    print("=" * 60)
    
    load_model()
    
    print("\n📍 Server Information:")
    print("   URL: http://localhost:5000")
    print("   URL: http://127.0.0.1:5000")
    print("\n" + "=" * 60)
    print("✅ Server ready! Buka browser dan kunjungi:")
    print("   👉 http://localhost:5000")
    print("=" * 60 + "\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000, threaded=True)

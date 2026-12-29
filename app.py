"""
Web Application untuk testing Hand Gesture Detection
Menggunakan Flask + Real-time Webcam Stream
"""

from flask import Flask, render_template, Response, jsonify, request
from ultralytics import YOLO
import cv2
import numpy as np
import base64
import os
from datetime import datetime

app = Flask(__name__)

# Global variables
model = None
camera = None
confidence_threshold = 0.5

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
    
    # Cek alternative path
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
        
        # Deteksi dengan YOLO (jika model tersedia)
        if model is not None:
            results = model(frame, conf=confidence_threshold, verbose=False)
            frame = results[0].plot()
        else:
            # Demo mode - tampilkan text
            cv2.putText(frame, "Model belum tersedia - Training dulu!", 
                       (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
        
        # Encode frame ke JPEG
        ret, buffer = cv2.imencode('.jpg', frame)
        frame = buffer.tobytes()
        
        # Yield frame untuk streaming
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
    
    # Read image
    image_bytes = file.read()
    nparr = np.frombuffer(image_bytes, np.uint8)
    image = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
    
    if model is None:
        return jsonify({'error': 'Model not loaded'}), 500
    
    # Deteksi
    results = model(image, conf=confidence_threshold, verbose=False)
    
    # Annotate image
    annotated = results[0].plot()
    
    # Convert ke base64
    ret, buffer = cv2.imencode('.jpg', annotated)
    img_base64 = base64.b64encode(buffer).decode('utf-8')
    
    # Get detections
    detections = []
    for box in results[0].boxes:
        class_id = int(box.cls[0])
        confidence = float(box.conf[0])
        bbox = box.xyxy[0].tolist()
        
        detections.append({
            'gesture': class_names.get(class_id, 'Unknown'),
            'confidence': f"{confidence:.2%}",
            'bbox': bbox
        })
    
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
    
    # Load model
    load_model()
    
    print("\n📍 Server Information:")
    print("   URL: http://localhost:5000")
    print("   URL: http://127.0.0.1:5000")
    print("\n📌 Endpoints:")
    print("   GET  /           - Homepage")
    print("   GET  /video_feed - Webcam stream")
    print("   POST /upload     - Upload image")
    print("   POST /set_confidence - Set threshold")
    print("   GET  /status     - App status")
    
    print("\n" + "=" * 60)
    print("✅ Server ready! Buka browser dan kunjungi:")
    print("   👉 http://localhost:5000")
    print("=" * 60 + "\n")
    
    # Run Flask app
    app.run(debug=True, host='0.0.0.0', port=5000, threaded=True)

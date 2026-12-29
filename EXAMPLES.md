# 💡 CONTOH PENGGUNAAN

## 🎯 Use Cases

### 1. Media Player Control
Kontrol video/musik dengan gestur tangan:
- Angka 1-5: Volume level
- Angka 6: Next track
- Angka 7: Previous track
- Angka 8: Play/Pause
- Angka 9: Mute
- Angka 10: Close player

### 2. Pembelajaran Interaktif
Game edukasi untuk anak-anak:
- Deteksi gestur angka
- Score dan reward system
- Latihan menghitung

### 3. Smart Home Control
Kontrol perangkat rumah:
- Angka 1-5: Brightness level
- Angka 6-10: Scene presets

### 4. Presentation Tool
Kontrol slideshow:
- Angka 1: Previous slide
- Angka 2: Next slide
- Angka 5: Pause/Resume
- Angka 10: End presentation

---

## 🐍 Code Examples

### Example 1: Basic Detection
```python
from ultralytics import YOLO
import cv2

# Load model
model = YOLO('models/hand_gesture_best.pt')

# Load image
image = cv2.imread('test.jpg')

# Detect
results = model(image, conf=0.5)

# Get predictions
for box in results[0].boxes:
    class_id = int(box.cls[0])
    confidence = float(box.conf[0])
    print(f"Detected: Class {class_id}, Confidence: {confidence:.2f}")

# Show result
annotated = results[0].plot()
cv2.imshow('Result', annotated)
cv2.waitKey(0)
```

### Example 2: Webcam with Action
```python
from ultralytics import YOLO
import cv2

model = YOLO('models/hand_gesture_best.pt')
cap = cv2.VideoCapture(0)

gestures = {
    0: "Satu", 1: "Dua", 2: "Tiga", 3: "Empat", 4: "Lima",
    5: "Enam", 6: "Tujuh", 7: "Delapan", 8: "Sembilan", 9: "Sepuluh"
}

while True:
    ret, frame = cap.read()
    if not ret:
        break
    
    frame = cv2.flip(frame, 1)
    results = model(frame, conf=0.6, verbose=False)
    
    # Get highest confidence detection
    if len(results[0].boxes) > 0:
        best_box = max(results[0].boxes, key=lambda x: x.conf[0])
        class_id = int(best_box.cls[0])
        confidence = float(best_box.conf[0])
        
        gesture_name = gestures.get(class_id, "Unknown")
        
        # Perform action based on gesture
        if gesture_name == "Satu":
            print("Action: Volume Down")
        elif gesture_name == "Lima":
            print("Action: Volume Up")
        elif gesture_name == "Sepuluh":
            print("Action: Exit")
            break
    
    # Display
    annotated = results[0].plot()
    cv2.imshow('Gesture Control', annotated)
    
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
```

### Example 3: Gesture Counter
```python
from ultralytics import YOLO
import cv2
from collections import Counter
import time

model = YOLO('models/hand_gesture_best.pt')
cap = cv2.VideoCapture(0)

gesture_history = []
last_gesture = None
last_change_time = time.time()
COOLDOWN = 1.0  # 1 second cooldown

while True:
    ret, frame = cap.read()
    if not ret:
        break
    
    frame = cv2.flip(frame, 1)
    results = model(frame, conf=0.7, verbose=False)
    
    current_gesture = None
    if len(results[0].boxes) > 0:
        best_box = max(results[0].boxes, key=lambda x: x.conf[0])
        current_gesture = int(best_box.cls[0])
    
    # Detect gesture change with cooldown
    current_time = time.time()
    if current_gesture != last_gesture and (current_time - last_change_time) > COOLDOWN:
        if current_gesture is not None:
            gesture_history.append(current_gesture)
            print(f"Detected: Angka {current_gesture + 1}")
        last_gesture = current_gesture
        last_change_time = current_time
    
    # Display stats
    annotated = results[0].plot()
    
    # Add counter overlay
    if gesture_history:
        counts = Counter(gesture_history)
        y_offset = 100
        cv2.putText(annotated, "Gesture Count:", (10, y_offset), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
        for gesture, count in counts.most_common(5):
            y_offset += 30
            text = f"Angka {gesture + 1}: {count}x"
            cv2.putText(annotated, text, (10, y_offset), 
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1)
    
    cv2.imshow('Gesture Counter', annotated)
    
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()

# Print summary
print("\n=== Summary ===")
counts = Counter(gesture_history)
for gesture, count in counts.most_common():
    print(f"Angka {gesture + 1}: {count} kali")
```

### Example 4: Save Detection Results
```python
from ultralytics import YOLO
import cv2
import os
from datetime import datetime

model = YOLO('models/hand_gesture_best.pt')
image_folder = 'test_images'
output_folder = 'results'

os.makedirs(output_folder, exist_ok=True)

for img_name in os.listdir(image_folder):
    if not img_name.lower().endswith(('.jpg', '.jpeg', '.png')):
        continue
    
    img_path = os.path.join(image_folder, img_name)
    image = cv2.imread(img_path)
    
    if image is None:
        continue
    
    # Detect
    results = model(image, conf=0.5, verbose=False)
    
    # Annotate
    annotated = results[0].plot()
    
    # Get detections info
    detections = []
    for box in results[0].boxes:
        class_id = int(box.cls[0])
        confidence = float(box.conf[0])
        detections.append({
            'class': class_id + 1,  # 1-10
            'confidence': confidence
        })
    
    # Save image
    output_path = os.path.join(output_folder, f"detected_{img_name}")
    cv2.imwrite(output_path, annotated)
    
    # Save text report
    report_path = os.path.join(output_folder, f"detected_{img_name}.txt")
    with open(report_path, 'w') as f:
        f.write(f"Image: {img_name}\n")
        f.write(f"Timestamp: {datetime.now()}\n")
        f.write(f"Detections: {len(detections)}\n\n")
        for i, det in enumerate(detections, 1):
            f.write(f"Detection {i}:\n")
            f.write(f"  Gesture: Angka {det['class']}\n")
            f.write(f"  Confidence: {det['confidence']:.2%}\n\n")
    
    print(f"Processed: {img_name} -> {len(detections)} detections")

print(f"\nAll results saved to: {output_folder}/")
```

### Example 5: Video Processing
```python
from ultralytics import YOLO
import cv2

model = YOLO('models/hand_gesture_best.pt')

# Input/output paths
input_video = 'input_video.mp4'
output_video = 'output_video.mp4'

# Open video
cap = cv2.VideoCapture(input_video)

# Get video properties
fps = int(cap.get(cv2.CAP_PROP_FPS))
width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

# Create video writer
fourcc = cv2.VideoWriter_fourcc(*'mp4v')
out = cv2.VideoWriter(output_video, fourcc, fps, (width, height))

print(f"Processing video: {total_frames} frames at {fps} FPS")

frame_count = 0
while True:
    ret, frame = cap.read()
    if not ret:
        break
    
    frame_count += 1
    
    # Detect
    results = model(frame, conf=0.6, verbose=False)
    
    # Annotate
    annotated = results[0].plot()
    
    # Write frame
    out.write(annotated)
    
    # Progress
    if frame_count % 30 == 0:
        progress = (frame_count / total_frames) * 100
        print(f"Progress: {progress:.1f}% ({frame_count}/{total_frames})")

# Release
cap.release()
out.release()

print(f"\n✅ Video saved: {output_video}")
```

### Example 6: REST API Server
```python
from flask import Flask, request, jsonify
from ultralytics import YOLO
import cv2
import numpy as np
import base64

app = Flask(__name__)
model = YOLO('models/hand_gesture_best.pt')

@app.route('/detect', methods=['POST'])
def detect():
    """
    Endpoint untuk deteksi gestur dari image
    
    POST body:
    {
        "image": "base64_encoded_image"
    }
    """
    try:
        # Get image from request
        data = request.get_json()
        image_b64 = data['image']
        
        # Decode base64
        image_bytes = base64.b64decode(image_b64)
        nparr = np.frombuffer(image_bytes, np.uint8)
        image = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
        
        # Detect
        results = model(image, conf=0.5, verbose=False)
        
        # Format response
        detections = []
        for box in results[0].boxes:
            class_id = int(box.cls[0])
            confidence = float(box.conf[0])
            bbox = box.xyxy[0].tolist()
            
            detections.append({
                'gesture': f'Angka {class_id + 1}',
                'class_id': class_id,
                'confidence': confidence,
                'bbox': {
                    'x1': bbox[0],
                    'y1': bbox[1],
                    'x2': bbox[2],
                    'y2': bbox[3]
                }
            })
        
        return jsonify({
            'success': True,
            'num_detections': len(detections),
            'detections': detections
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 400

@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'ok', 'model_loaded': True})

if __name__ == '__main__':
    print("🚀 Starting Gesture Detection API Server...")
    print("📍 Endpoints:")
    print("   POST /detect - Detect gestures from image")
    print("   GET  /health - Health check")
    app.run(host='0.0.0.0', port=5000)
```

---

## 🎮 Integration Examples

### Media Player (VLC)
```python
import subprocess

gesture_actions = {
    0: lambda: subprocess.run(['vlc-ctrl', 'volume', 'down']),
    4: lambda: subprocess.run(['vlc-ctrl', 'volume', 'up']),
    5: lambda: subprocess.run(['vlc-ctrl', 'next']),
    6: lambda: subprocess.run(['vlc-ctrl', 'prev']),
    7: lambda: subprocess.run(['vlc-ctrl', 'pause']),
}

# In detection loop:
if current_gesture in gesture_actions:
    gesture_actions[current_gesture]()
```

### Keyboard Control (pyautogui)
```python
import pyautogui

gesture_to_key = {
    0: 'left',      # Angka 1 -> Left arrow
    1: 'right',     # Angka 2 -> Right arrow
    2: 'up',        # Angka 3 -> Up arrow
    3: 'down',      # Angka 4 -> Down arrow
    4: 'space',     # Angka 5 -> Space (pause/play)
    9: 'esc',       # Angka 10 -> Escape
}

# In detection loop:
if current_gesture in gesture_to_key:
    pyautogui.press(gesture_to_key[current_gesture])
```

### Smart Home (MQTT)
```python
import paho.mqtt.client as mqtt

client = mqtt.Client()
client.connect("mqtt_broker", 1883, 60)

gesture_to_topic = {
    0: ('home/light/brightness', '10'),
    1: ('home/light/brightness', '20'),
    2: ('home/light/brightness', '50'),
    3: ('home/light/brightness', '100'),
    4: ('home/light/power', 'off'),
}

# In detection loop:
if current_gesture in gesture_to_topic:
    topic, message = gesture_to_topic[current_gesture]
    client.publish(topic, message)
```

---

## 📊 Advanced Features

### Confidence Filtering
```python
# Multiple confidence thresholds
def classify_detection(confidence):
    if confidence > 0.9:
        return "Very Confident"
    elif confidence > 0.7:
        return "Confident"
    elif confidence > 0.5:
        return "Uncertain"
    else:
        return "Low Confidence"
```

### Temporal Smoothing
```python
from collections import deque

class GestureSmoothing:
    def __init__(self, window_size=5):
        self.history = deque(maxlen=window_size)
    
    def add(self, gesture):
        self.history.append(gesture)
    
    def get_smoothed(self):
        if not self.history:
            return None
        # Return most common gesture in window
        return max(set(self.history), key=self.history.count)

smoother = GestureSmoothing(window_size=10)

# In detection loop:
if current_gesture is not None:
    smoother.add(current_gesture)
    stable_gesture = smoother.get_smoothed()
    # Use stable_gesture instead of current_gesture
```

---

## 🎯 Tips

1. **Adjust confidence threshold** berdasarkan use case:
   - Critical applications: 0.8+
   - General use: 0.5-0.7
   - Exploratory: 0.3-0.5

2. **Use temporal smoothing** untuk mengurangi flickering

3. **Add cooldown** untuk menghindari multiple triggers

4. **Log detections** untuk analysis dan debugging

5. **Handle edge cases:**
   - No detection
   - Multiple detections
   - Low confidence
   - Ambiguous gestures

---

Happy building! 🚀

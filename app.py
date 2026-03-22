from flask import Flask, request, jsonify, render_template
import base64
import cv2
import numpy as np
from ultralytics import YOLO
from sms_alert import send_sms
import time
import torch

app = Flask(__name__)

# Initialize high-accuracy garbage detector
class GarbageDetector:
    def __init__(self):
        # Check if GPU is available
        device = 0 if torch.cuda.is_available() else 'cpu'
        print(f"Using device: {'GPU' if device == 0 else 'CPU'}")
        
        # Load high-quality pre-trained trash detection model
        self.model = YOLO("models/trash_mbari_09072023_640imgsz_50epochs_yolov8.pt")
        self.device = device
        self.confidence_threshold = 0.6  # Optimized threshold for high accuracy
        
    def detect(self, frame):
        """Detect garbage in frame with high accuracy"""
        try:
            results = self.model(frame, device=self.device, conf=self.confidence_threshold)
            
            garbage_detections = []
            for r in results:
                boxes = r.boxes
                for box in boxes:
                    conf = float(box.conf[0])
                    cls = int(box.cls[0])
                    
                    # Focus on trash class (class 0) for highest accuracy
                    if cls == 0 and conf > self.confidence_threshold:  # trash class
                        x1, y1, x2, y2 = map(int, box.xyxy[0])
                        detection = {
                            'bbox': [x1, y1, x2, y2],
                            'confidence': conf,
                            'class': 'trash'
                        }
                        garbage_detections.append(detection)
                        
                        # Draw bounding box
                        cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
                        cv2.putText(frame, f"Trash {conf:.2f}", 
                                   (x1, y1-10), cv2.FONT_HERSHEY_SIMPLEX, 
                                   0.7, (0, 255, 0), 2)
            
            return frame, len(garbage_detections) > 0, garbage_detections
            
        except Exception as e:
            print(f"Detection error: {e}")
            return frame, False, []

# Initialize detector
detector = GarbageDetector()

last_sms_time = 0


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/detect", methods=["POST"])
def detect():
    global last_sms_time

    try:
        data = request.json["image"]
        
        # Check if image data is valid
        if not data or "," not in data:
            return jsonify({
                "status": "error",
                "message": "Invalid image data"
            }), 400

        image_data = base64.b64decode(data.split(",")[1])
        np_arr = np.frombuffer(image_data, np.uint8)
        frame = cv2.imdecode(np_arr, cv2.IMREAD_COLOR)
        
        # Check if frame was decoded successfully
        if frame is None:
            return jsonify({
                "status": "error",
                "message": "Failed to decode image"
            }), 400

        # Use enhanced detector
        frame, garbage, detections = detector.detect(frame)

        # Send SMS if garbage detected and enough time has passed
        if garbage and time.time() - last_sms_time > 120:
            try:
                send_sms()
                last_sms_time = time.time()
            except Exception as e:
                print(f"SMS failed: {e}")
                # Don't crash the app if SMS fails

        # Encode result image
        _, buffer = cv2.imencode('.jpg', frame)
        frame_base64 = base64.b64encode(buffer).decode("utf-8")

        return jsonify({
            "status": "garbage" if garbage else "clean",
            "image": frame_base64,
            "detections": detections,
            "detection_count": len(detections)
        })
        
    except Exception as e:
        print(f"Detection error: {e}")
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500


if __name__ == "__main__":
    app.run(debug=True)
from flask import Flask, request, jsonify, render_template
import base64
import cv2
import numpy as np
from ultralytics import YOLO
import torch
import os

app = Flask(__name__)

# Simple garbage detector
class SimpleGarbageDetector:
    def __init__(self):
        # Check if GPU is available
        device = 0 if torch.cuda.is_available() else 'cpu'
        print(f"Using device: {'GPU' if device == 0 else 'CPU'}")
        
        # Load model
        model_path = "models/trash_mbari_09072023_640imgsz_50epochs_yolov8.pt"
        if not os.path.exists(model_path):
            print(f"Model not found: {model_path}")
            self.model = None
            return
            
        try:
            self.model = YOLO(model_path)
            self.device = device
            self.confidence_threshold = 0.6
            print("Model loaded successfully!")
        except Exception as e:
            print(f"Failed to load model: {e}")
            self.model = None
        
    def detect(self, frame):
        """Simple detection with error handling"""
        if self.model is None:
            return frame, False, []
        
        try:
            # Run inference
            results = self.model(frame, device=self.device, conf=self.confidence_threshold, verbose=False)
            
            garbage_detections = []
            for r in results:
                if hasattr(r, 'boxes') and r.boxes is not None:
                    for box in r.boxes:
                        try:
                            conf = float(box.conf[0])
                            cls = int(box.cls[0])
                            
                            # Focus on trash class (class 0)
                            if cls == 0 and conf > self.confidence_threshold:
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
                        except Exception as e:
                            print(f"Box processing error: {e}")
                            continue
            
            return frame, len(garbage_detections) > 0, garbage_detections
            
        except Exception as e:
            print(f"Detection error: {e}")
            return frame, False, []

# Initialize detector
detector = SimpleGarbageDetector()

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/detect", methods=["POST"])
def detect():
    try:
        # Get JSON data
        if not request.is_json:
            return jsonify({
                "status": "error",
                "message": "Request must be JSON"
            }), 400
        
        data = request.get_json()
        if not data or "image" not in data:
            return jsonify({
                "status": "error", 
                "message": "No image data provided"
            }), 400
        
        image_data = data["image"]
        
        # Validate image data
        if not image_data or "," not in image_data:
            return jsonify({
                "status": "error",
                "message": "Invalid image data format"
            }), 400
        
        # Decode image
        try:
            # Remove data URL prefix if present
            if image_data.startswith('data:'):
                image_data = image_data.split(',')[1]
            
            image_bytes = base64.b64decode(image_data)
            np_arr = np.frombuffer(image_bytes, np.uint8)
            frame = cv2.imdecode(np_arr, cv2.IMREAD_COLOR)
            
            if frame is None:
                return jsonify({
                    "status": "error",
                    "message": "Failed to decode image"
                }), 400
                
        except Exception as e:
            return jsonify({
                "status": "error",
                "message": f"Image decoding error: {str(e)}"
            }), 400
        
        # Run detection
        frame, garbage, detections = detector.detect(frame)
        
        # Encode result image
        try:
            _, buffer = cv2.imencode('.jpg', frame)
            frame_base64 = base64.b64encode(buffer).decode("utf-8")
        except Exception as e:
            return jsonify({
                "status": "error",
                "message": f"Image encoding error: {str(e)}"
            }), 500
        
        # Return success
        return jsonify({
            "status": "garbage" if garbage else "clean",
            "image": frame_base64,
            "detections": detections,
            "detection_count": len(detections)
        })
        
    except Exception as e:
        print(f"Server error: {e}")
        return jsonify({
            "status": "error",
            "message": f"Server error: {str(e)}"
        }), 500

@app.route("/health")
def health():
    """Health check endpoint"""
    return jsonify({
        "status": "healthy",
        "model_loaded": detector.model is not None,
        "device": "GPU" if detector.device == 0 else "CPU"
    })

if __name__ == "__main__":
    print("Starting Simple Garbage Detection API...")
    print("Access at: http://127.0.0.1:5000")
    app.run(host='127.0.0.1', port=5000, debug=False)

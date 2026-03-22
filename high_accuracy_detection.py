from ultralytics import YOLO
import torch
import cv2
import numpy as np
import os

class HighAccuracyGarbageDetector:
    def __init__(self):
        # Check if GPU is available
        self.device = 0 if torch.cuda.is_available() else 'cpu'
        print(f"Using device: {'GPU' if self.device == 0 else 'CPU'}")
        
        # Load high-quality pre-trained trash detection model
        self.model = YOLO("models/trash_mbari_09072023_640imgsz_50epochs_yolov8.pt")
        
        # Class mapping - focus on trash detection
        self.trash_classes = {
            0: 'trash',      # Main trash class
            # Other classes that could be considered waste:
            1: 'eel', 2: 'rov', 3: 'starfish', 4: 'fish', 5: 'crab',
            6: 'plant', 7: 'animal_misc', 8: 'shells', 9: 'bird',
            10: 'shark', 11: 'jellyfish', 12: 'ray'
        }
        
        # Confidence threshold for high accuracy
        self.confidence_threshold = 0.7
        
    def detect_garbage(self, image_path, save_result=True):
        """
        Detect garbage in an image with high accuracy
        Returns: detection results and processed image
        """
        # Run inference
        results = self.model(image_path, device=self.device, conf=self.confidence_threshold)
        
        # Process results
        detections = []
        image = cv2.imread(image_path)
        
        for r in results:
            boxes = r.boxes
            for box in boxes:
                # Get detection info
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                conf = float(box.conf[0])
                cls = int(box.cls[0])
                class_name = self.trash_classes.get(cls, 'unknown')
                
                # Focus on trash and related waste items
                if class_name == 'trash' or conf > 0.8:
                    detection = {
                        'class': class_name,
                        'confidence': conf,
                        'bbox': [x1, y1, x2, y2]
                    }
                    detections.append(detection)
                    
                    # Draw bounding box
                    color = (0, 255, 0) if class_name == 'trash' else (255, 0, 0)
                    label = f"{class_name}: {conf:.2f}"
                    cv2.rectangle(image, (x1, y1), (x2, y2), color, 2)
                    cv2.putText(image, label, (x1, y1-10), 
                               cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 2)
        
        # Save result if requested
        if save_result:
            output_path = image_path.replace('.', '_detected.')
            cv2.imwrite(output_path, image)
            print(f"Result saved to: {output_path}")
        
        return {
            'detections': detections,
            'garbage_found': len(detections) > 0,
            'image': image
        }
    
    def test_on_dataset(self, test_dir="GARBAGE CLASSIFICATION/test/images", num_samples=10):
        """Test the model on sample images from your dataset"""
        if not os.path.exists(test_dir):
            print(f"Test directory not found: {test_dir}")
            return
        
        test_images = [f for f in os.listdir(test_dir) 
                      if f.endswith(('.jpg', '.jpeg', '.png'))][:num_samples]
        
        print(f"Testing on {len(test_images)} images...")
        
        total_detections = 0
        for img_name in test_images:
            img_path = os.path.join(test_dir, img_name)
            result = self.detect_garbage(img_path, save_result=False)
            
            print(f"\n{img_name}:")
            if result['garbage_found']:
                for det in result['detections']:
                    print(f"  - {det['class']}: {det['confidence']:.3f}")
                total_detections += 1
            else:
                print("  No garbage detected")
        
        accuracy = (total_detections / len(test_images)) * 100
        print(f"\nDetection Rate: {accuracy:.1f}% ({total_detections}/{len(test_images)} images)")
        
        return accuracy

def main():
    # Initialize detector
    detector = HighAccuracyGarbageDetector()
    
    # Test on your dataset
    print("Testing high-accuracy garbage detector...")
    accuracy = detector.test_on_dataset(num_samples=5)
    
    # Test on a single image
    test_dir = "GARBAGE CLASSIFICATION/test/images"
    if os.path.exists(test_dir):
        test_images = [f for f in os.listdir(test_dir) 
                      if f.endswith(('.jpg', '.jpeg', '.png'))]
        if test_images:
            sample_image = os.path.join(test_dir, test_images[0])
            print(f"\nDetailed analysis of {test_images[0]}:")
            result = detector.detect_garbage(sample_image, save_result=True)
            
            print(f"Garbage found: {result['garbage_found']}")
            for det in result['detections']:
                print(f"  - {det['class']}: {det['confidence']:.3f}")

if __name__ == "__main__":
    main()

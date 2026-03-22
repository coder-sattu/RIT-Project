from ultralytics import YOLO
import torch
import cv2
import numpy as np

def test_model():
    # Check if GPU is available
    device = 0 if torch.cuda.is_available() else 'cpu'
    print(f"Testing on device: {'GPU' if device == 0 else 'CPU'}")
    
    # Load the high-quality pre-trained trash detection model
    model = YOLO("models/trash_mbari_09072023_640imgsz_50epochs_yolov8.pt")
    
    # Print model information
    print(f"Model info: {model.model}")
    print(f"Model names: {model.names}")
    
    # Test on a sample image from your dataset if available
    import os
    test_images_dir = "GARBAGE CLASSIFICATION/test/images"
    if os.path.exists(test_images_dir):
        test_images = [f for f in os.listdir(test_images_dir) if f.endswith(('.jpg', '.jpeg', '.png'))]
        if test_images:
            # Test on first 3 images
            for i, img_name in enumerate(test_images[:3]):
                img_path = os.path.join(test_images_dir, img_name)
                print(f"\nTesting on {img_name}:")
                
                # Run inference
                results = model(img_path, device=device)
                
                # Print results
                for r in results:
                    boxes = r.boxes
                    if len(boxes) > 0:
                        for j, box in enumerate(boxes):
                            cls = int(box.cls[0])
                            conf = float(box.conf[0])
                            class_name = model.names[cls]
                            print(f"  Detection {j+1}: {class_name} (confidence: {conf:.4f})")
                    else:
                        print("  No detections")
    else:
        print("Test images directory not found. Model loaded successfully!")
    
    print(f"\nModel is ready for use!")
    return model

if __name__ == "__main__":
    model = test_model()

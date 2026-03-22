from ultralytics import YOLO
import torch

def main():
    # Check if GPU is available
    device = 0 if torch.cuda.is_available() else 'cpu'
    print(f"Using device: {'GPU' if device == 0 else 'CPU'}")
    
    # Load the high-quality pre-trained trash detection model
    model = YOLO("models/trash_mbari_09072023_640imgsz_50epochs_yolov8.pt")
    
    # Fine-tune on your specific dataset with optimized hyperparameters
    results = model.train(
        data="data.yaml",
        epochs=50,              # Fine-tuning requires fewer epochs
        imgsz=640,              # Use the same image size as pre-trained model
        batch=4,                # Conservative batch size for GTX 1650
        name="enhanced_garbage_detector",
        device=device,
        amp=False,              # Disable AMP to avoid the issue
        
        # Fine-tuning specific parameters
        lr0=0.001,              # Lower learning rate for fine-tuning
        lrf=0.01,               # Final learning rate
        momentum=0.937,         # Momentum
        weight_decay=0.0005,    # Weight decay for regularization
        warmup_epochs=3,        # Warmup epochs
        
        # Data augmentation (lighter for fine-tuning)
        hsv_h=0.01,             # Light hue augmentation
        hsv_s=0.5,              # Saturation augmentation
        hsv_v=0.3,              # Value augmentation
        degrees=10.0,           # Small rotation
        translate=0.05,         # Small translation
        scale=0.3,              # Scale
        shear=0.0,              # No shear
        perspective=0.0,       # No perspective
        flipud=0.0,             # No vertical flip
        fliplr=0.5,             # Horizontal flip
        mosaic=0.5,             # Lighter mosaic
        mixup=0.0,              # No mixup for fine-tuning
        
        # Training optimization
        patience=30,            # Early stopping patience
        save_period=5,          # Save checkpoint every 5 epochs
        save_json=True,         # Save results to JSON
        exist_ok=False,         # Don't overwrite existing model
        pretrained=True,        # Use pretrained weights
        optimizer='AdamW',      # AdamW optimizer for better fine-tuning
        verbose=True,           # Verbose output
        workers=4,              # Reduce workers to prevent memory issues
        
        # Model-specific parameters
        nbs=64,                 # Nominal batch size
        overlap_mask=True,      # Overlap masks
        mask_ratio=4,           # Mask ratio
        dropout=0.0,            # No dropout for fine-tuning
        val=True,               # Validate during training
        plots=True,             # Save training plots
        
        # Freeze early layers to preserve pre-trained features
        freeze=10,              # Freeze first 10 layers
    )
    
    print("Training completed!")
    print(f"Best model saved at: runs/detect/enhanced_garbage_detector/weights/best.pt")
    
    # Validate the model
    print("\nValidating model...")
    metrics = model.val()
    print(f"mAP50: {metrics.box.map50:.4f}")
    print(f"mAP50-95: {metrics.box.map:.4f}")
    
    return results

if __name__ == "__main__":
    main()

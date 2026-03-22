from ultralytics import YOLO

def main():
    # Use a larger model for better accuracy
    model = YOLO("yolov8s.pt")  # Small model instead of nano for better accuracy
    
    # Train with optimized hyperparameters for high accuracy
    model.train(
        data="data.yaml",
        epochs=100,              # More epochs for better convergence
        imgsz=416,              # Smaller image size to reduce memory usage
        batch=4,                # Very small batch size for 4GB GTX 1650
        name="garbage_detector",
        device=0,                 # Use GPU for faster training
        
        # Enhanced training parameters for higher accuracy
        lr0=0.01,               # Initial learning rate
        lrf=0.01,               # Final learning rate
        momentum=0.937,         # Momentum
        weight_decay=0.0005,    # Weight decay for regularization
        warmup_epochs=3,        # Warmup epochs
        warmup_momentum=0.8,    # Warmup momentum
        warmup_bias_lr=0.1,     # Warmup bias learning rate
        
        # Data augmentation parameters
        hsv_h=0.015,            # Hue augmentation
        hsv_s=0.7,              # Saturation augmentation
        hsv_v=0.4,              # Value augmentation
        degrees=0.0,            # Rotation
        translate=0.1,          # Translation
        scale=0.5,              # Scale
        shear=0.0,              # Shear
        perspective=0.0,        # Perspective
        flipud=0.0,             # Vertical flip
        fliplr=0.5,             # Horizontal flip
        mosaic=1.0,             # Mosaic augmentation
        mixup=0.0,              # Mixup augmentation
        
        # Training optimization
        patience=50,            # Early stopping patience
        save_period=10,         # Save checkpoint every N epochs
        save_json=True,         # Save results to JSON
        exist_ok=False,         # Overwrite existing model
        pretrained=True,        # Use pretrained weights
        optimizer='Adam',       # Use Adam optimizer
        verbose=True,           # Verbose output
        workers=4,              # Reduce workers to prevent memory issues
        
        # Model-specific parameters
        nbs=64,                 # Nominal batch size
        overlap_mask=True,      # Overlap masks
        mask_ratio=4,           # Mask ratio
        dropout=0.0,            # Dropout
        val=True,               # Validate during training
        plots=True,             # Save training plots
    )

if __name__ == "__main__":
    main()
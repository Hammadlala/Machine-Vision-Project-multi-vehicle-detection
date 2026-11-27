
from ultralytics import YOLO
from pathlib import Path

# Trained model
model_path = r"C:\Users\Admin\Downloads\MachineVision\MCTA-4364-Machine-Vision\runs\detect\yolov8n_baseline2\weights\best.pt"

# Test images folder
image_dir = Path(r"C:\Users\Admin\Downloads\MachineVision\MCTA-4364-Machine-Vision\MVproject\3-lc-multi-vehicle-detection-challenge\multi-vehicle_kaggle_competition_starter_kit_files\data\test\images")

# Selected images
image_names = [
    "MVI_20012_img00410_jpg.rf.db40e073eaafa8a1fde015ad252773d4.jpg",
    "MVI_20012_img00895_jpg.rf.ab19a9a0031de97873a395d726e09929.jpg",
    "MVI_40905_img01198_jpg.rf.91a9882ff509e38624d42b332a58a62c.jpg"
]

images = [str(image_dir / name) for name in image_names]

# Load model
model = YOLO(model_path)

# Generate visual predictions
model.predict(
    source=images,
    conf=0.25,
    imgsz=640,
    device=0,
    save=True,
    project="visual_inspection",
    name="selected_images"
)

print("Visual inspection images saved.")

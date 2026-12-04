
from pathlib import Path
from ultralytics import YOLO

# Get project root folder
ROOT = Path(__file__).resolve().parent

# Model and dataset paths
MODEL_PATH = ROOT / "models" / "plant_disease_best.pt"
DATA_PATH = ROOT / "dataset" / "data.yaml"

# Check files exist
if not MODEL_PATH.exists():
    raise FileNotFoundError(f"Model not found: {MODEL_PATH}")

if not DATA_PATH.exists():
    raise FileNotFoundError(f"Dataset YAML not found: {DATA_PATH}")

# Load trained model
model = YOLO(str(MODEL_PATH))

print("Starting test dataset evaluation...")

# Evaluate using test images
metrics = model.val(
    data=str(DATA_PATH),
    split="test",
    imgsz=640,
    plots=True,
    project=str(ROOT / "runs"),
    name="test_evaluation"
)

print("\nTEST EVALUATION COMPLETED")
print("Precision:", metrics.box.mp)
print("Recall:", metrics.box.mr)
print("mAP50:", metrics.box.map50)
print("mAP50-95:", metrics.box.map)

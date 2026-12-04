
from pathlib import Path
from ultralytics import YOLO

ROOT = Path(__file__).resolve().parent

MODEL_PATH = ROOT / "models" / "plant_disease_best.pt"

# Load your trained model
model = YOLO(str(MODEL_PATH))

# Enter the path of a plant image
image_path = input("/Users/seerapujayanthkumarreddy/Downloads/muti crop disease.j/Multi_Crop_Plant_Disease/dataset/train/images/cordana-134-_jpeg.rf.2e22583c55e8a25a6ee3131f3663d338.jpg")

# Predict
results = model.predict(
    source=image_path,
    conf=0.25,
    save=True,
    project=str(ROOT / "runs"),
    name="sample_prediction"
)

for result in results:
    for box in result.boxes:
        class_id = int(box.cls[0])
        confidence = float(box.conf[0])

        print("Disease:", model.names[class_id])
        print("Confidence:", round(confidence * 100, 2), "%")

print("Prediction completed!")

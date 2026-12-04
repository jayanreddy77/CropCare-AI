
from pathlib import Path
from ultralytics import YOLO

ROOT = Path(__file__).resolve().parent.parent
MODEL_PATH = ROOT / "models" / "plant_disease_best.pt"

if not MODEL_PATH.exists():
    raise FileNotFoundError(f"Model not found: {MODEL_PATH}")

model = YOLO(str(MODEL_PATH))


def predict_disease(image_path):
    results = model.predict(
        source=image_path,
        conf=0.05,
        imgsz=640,
        verbose=False
    )

    predictions = []

    for result in results:
        for box in result.boxes:
            class_id = int(box.cls[0])
            confidence = float(box.conf[0])

            predictions.append({
                "disease": model.names[class_id],
                "confidence": round(confidence * 100, 2)
            })

    predictions.sort(
        key=lambda x: x["confidence"],
        reverse=True
    )

    return predictions


from ultralytics import YOLO
from pathlib import Path
import torch
import shutil

# Main project directory
ROOT = Path(__file__).resolve().parent

# Dataset YAML
DATA_YAML = ROOT / "dataset" / "data.yaml"

# Project folders
MODEL_DIR = ROOT / "models"
RUNS_DIR = ROOT / "runs"

MODEL_DIR.mkdir(exist_ok=True)
RUNS_DIR.mkdir(exist_ok=True)


def main():

    # Select available device
    if torch.backends.mps.is_available():
        device = "mps"
    else:
        device = "cpu"

    print("Selected device:", device)

    print("Loading pretrained YOLO26 Nano model...")

    # Load pretrained model
    model = YOLO("yolo26n.pt")

    print("Starting Multi-Crop Plant Disease Training...")

    # Train model
    model.train(
        data=str(DATA_YAML),
        epochs=20,
        imgsz=640,
        batch=4,
        device=device,
        workers=2,
        project=str(RUNS_DIR),
        name="multi_crop_disease",
        patience=20,
        save=True,
        plots=True,
        pretrained=True
    )

    # Locate best trained weights
    best_weights = (
        RUNS_DIR /
        "multi_crop_disease" /
        "weights" /
        "best.pt"
    )

    if best_weights.exists():

        final_model = MODEL_DIR / "plant_disease_best.pt"

        shutil.copy2(best_weights, final_model)

        print("\nTraining completed successfully!")
        print("Best model saved at:", final_model)

    else:
        print("Training completed, but best.pt was not found.")


if __name__ == "__main__":
    main()

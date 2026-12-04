
from pathlib import Path
import shutil
import uuid

from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from backend.predict import predict_disease
from backend.database import create_table, get_disease

ROOT = Path(__file__).resolve().parent.parent
UPLOAD_DIR = ROOT / "backend" / "uploads"

UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

app = FastAPI(
    title="Multi-Crop Plant Disease Detection API",
    description="API for detecting plant diseases using YOLO26",
    version="1.0"
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def startup():
    create_table()


@app.get("/")
def home():
    return {
        "message": "Multi-Crop Plant Disease Detection API is running"
    }


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/predict")
async def predict(file: UploadFile = File(...)):

    allowed_types = ["image/jpeg", "image/png", "image/jpg"]

    if file.content_type not in allowed_types:
        raise HTTPException(
            status_code=400,
            detail="Please upload a JPG or PNG image"
        )

    extension = Path(file.filename or "").suffix.lower()

    if extension not in [".jpg", ".jpeg", ".png"]:
        raise HTTPException(
            status_code=400,
            detail="Invalid image file extension"
        )

    image_path = UPLOAD_DIR / f"{uuid.uuid4().hex}{extension}"

    try:
        with image_path.open("wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        predictions = predict_disease(str(image_path))

        if not predictions:
            return {
                "success": True,
                "detected": False,
                "message": "No disease detected. Please try another clear plant image.",
                "predictions": []
            }

        best_prediction = predictions[0]

        disease_info = get_disease(best_prediction["disease"])

        return {
            "success": True,
            "detected": True,
            "prediction": best_prediction,
            "other_predictions": predictions[1:],
            "disease_information": disease_info
        }

    finally:
        await file.close()
        if image_path.exists():
            image_path.unlink()

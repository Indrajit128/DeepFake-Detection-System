# FastAPI backend for TrustChain
from fastapi import FastAPI, UploadFile, File
from preprocessing.pipeline import preprocess_media
from detection.engine import detect_deepfake
from verdict.verdict_engine import get_verdict
from logger.metadata_logger import log_metadata

app = FastAPI()

@app.post("/upload")
async def upload_media(file: UploadFile = File(...)):
    # Save and preprocess
    media_data = await file.read()
    preprocessed = preprocess_media(media_data, file.filename)
    # Deepfake detection
    detection_result = detect_deepfake(preprocessed)
    # Multimodal analysis and verdict
    verdict, confidence = get_verdict(detection_result)
    # Log metadata
    log_metadata(file.filename, verdict, confidence)
    return {"verdict": verdict, "confidence": confidence}

# ...existing code...

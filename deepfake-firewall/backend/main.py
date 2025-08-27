# FastAPI main entry point
from fastapi import FastAPI, UploadFile, File
from detector import detect_deepfake

app = FastAPI()

@app.post("/upload")
async def upload_media(file: UploadFile = File(...)):
    media_data = await file.read()
    result = detect_deepfake(media_data, file.filename)
    return result

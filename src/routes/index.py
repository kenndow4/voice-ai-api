# src/routes/audio_routes.py
from fastapi import APIRouter, File, UploadFile
from fastapi.responses import FileResponse
from src.services.audio_services import transcribe_audio_service

route = APIRouter()

@route.post("/upload-audio")
async def upload_audio(file: UploadFile = File(...)):
    audio_path = await transcribe_audio_service(file)
    print("audio recibido")

    return FileResponse(
        audio_path,
        media_type="audio/wav",
        filename="response.wav"
    )

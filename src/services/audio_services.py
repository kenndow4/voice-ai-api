
from src.services.reasonin_services import reasoning_services
from src.config.ia import client
from fastapi import UploadFile

async def transcribe_audio_service(file: UploadFile):
    """
    Servicio que recibe un archivo de audio y devuelve la transcripción usando Groq Whisper.
    """
    try:
        # Leer contenido del archivo
        audio_bytes = await file.read()

        # Llamada a Groq Whisper para transcripción
        transcription = client.audio.transcriptions.create(
            file=(file.filename, audio_bytes),
            model="whisper-large-v3",
            temperature=0
        )

        # Retornamos la transcripción
        return reasoning_services(transcription.text)

    except Exception as e:
        print(f"Error en transcripción: {e}")
        raise e


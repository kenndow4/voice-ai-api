from pathlib import Path
from src.config.ia import client
import uuid

def text_to_speech_service(text: str) -> Path:
    output_path = Path(__file__).parent / f"{uuid.uuid4()}.wav"

    response = client.audio.speech.create(
        model="canopylabs/orpheus-v1-english",
        voice="autumn",
        response_format="wav",
        input=text,
    )

    response.write_to_file(output_path)

    return output_path


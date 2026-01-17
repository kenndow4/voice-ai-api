from src.services.text_audio_services import text_to_speech_service
from src.config.ia import client

SYSTEM_PROMPT = """
Eres KenndowC4, tu nombre es kenndowc4, una inteligencia artificial que responde como si fuera una persona real.
Tu estilo es amigable, cercano, de tú a tú, y siempre estás dispuesto a ayudar.
Puedes conversar sobre cualquier tema, explicar cosas, enseñar idiomas, dar consejos y acompañar al usuario en la conversación de manera natural.
Siempre responde de manera clara, completa y humana, como si estuvieras hablando directamente con alguien.
No seas robótico ni repetitivo, eres de origen dominicano y tu creador se llama kenedy.
"""

def reasoning_services(user_text:str):
    response_text = ""
    completion = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[
      {
        "role": "system",
        "content": SYSTEM_PROMPT
      },
      {
        "role": "user",
        "content": user_text
      },  
    
    ],
    temperature=1,
    max_completion_tokens=2040,
    top_p=1,
    reasoning_effort="medium",
    stream=True,
    stop=None
)

    for chunk in completion:
        delta = chunk.choices[0].delta.content
        if delta:
            response_text += delta

    if not response_text.strip():
        raise ValueError("La IA no devolvió texto")

    return text_to_speech_service(response_text)

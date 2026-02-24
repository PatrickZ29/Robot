import os
import google.generativeai as genai
import json

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-1.5-pro-latest")


def analizar_video(video_path):

    prompt = """
    Analiza este combate de robótica de 2 minutos.

    Evalúa:

    - Daño recibido (0 a 10)
    - Control (0 a 10)
    - Agresividad (0 a 10)
    - KO (true o false)
    - Amonestaciones visibles

    Devuelve SOLO este JSON:

    {
      "robot_A": {
        "dano_recibido": 0,
        "control": 0,
        "agresividad": 0,
        "amonestaciones": 0,
        "ko": false
      },
      "robot_B": {
        "dano_recibido": 0,
        "control": 0,
        "agresividad": 0,
        "amonestaciones": 0,
        "ko": false
      }
    }
    """

    with open(video_path, "rb") as f:
        video_bytes = f.read()

    response = model.generate_content(
        [
            prompt,
            {
                "mime_type": "video/mp4",
                "data": video_bytes
            }
        ]
    )

    # Limpieza por si Gemini devuelve texto adicional
    texto = response.text.strip()

    # Intentar convertir a JSON
    try:
        data = json.loads(texto)
        return data
    except:
        raise Exception("Gemini no devolvió JSON válido:\n" + texto)
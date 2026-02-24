import random

def analizar_video(file_path: str):

    ganador = random.choice(["Robot A", "Robot B"])
    segundos = random.randint(0, 15)

    if segundos > 10:
        motivo = f"Robot perdió por inmovilidad de {segundos} segundos"
    else:
        motivo = "Ganador por mayor control del combate"

    return {
        "ganador": ganador,
        "segundos_inmovilidad": segundos,
        "motivo": motivo,
        "analisis_real": False
    }
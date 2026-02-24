def calcular_puntaje(datos):
    """
    Suma Ataque + Condición y determina ganador
    """
    A = datos["robot_A"]
    B = datos["robot_B"]

    # Si hay KO, gana el robot que no está KO
    if A["ko"] and not B["ko"]:
        return {"ganador": "Robot B", "puntaje": {"A": 0, "B": 11}}
    elif B["ko"] and not A["ko"]:
        return {"ganador": "Robot A", "puntaje": {"A": 11, "B": 0}}
    elif B["ko"] and A["ko"]:
        return {"ganador": "Empate KO", "puntaje": {"A": 0, "B": 0}}

    # Sumar Ataque + Condición
    puntaje_A = A["ataque"] + A["condicion"]
    puntaje_B = B["ataque"] + B["condicion"]

    if puntaje_A > puntaje_B:
        ganador = "Robot A"
    elif puntaje_B > puntaje_A:
        ganador = "Robot B"
    else:
        ganador = "Empate"

    return {
        "ganador": ganador,
        "puntaje": {"A": puntaje_A, "B": puntaje_B}
    }
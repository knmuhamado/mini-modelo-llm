# Puntuación de oraciones y generación del resumen extractivo.

import math
from src.preprocesamiento import normalizar, tokenizar, eliminar_stopwords


def puntuar_oraciones(
    oraciones: list[str],
    puntajes_palabras: dict[str, int]
) -> list[dict]:
    """
    Suma el puntaje de las palabras clave de cada oración.
    Devuelve lista de {'oracion', 'score', 'palabras_clave'} ordenada desc.
    """
    resultados = []
    for oracion in oraciones:
        palabras = eliminar_stopwords(tokenizar(normalizar(oracion)))
        score = sum(puntajes_palabras.get(p, 0) for p in palabras)
        claves = [p for p in palabras if p in puntajes_palabras]
        resultados.append({"oracion": oracion, "score": score, "palabras_clave": claves})

    return sorted(resultados, key=lambda x: x["score"], reverse=True)


def generar_resumen(
    oraciones_puntuadas: list[dict],
    oraciones_originales: list[str],
    proporcion: float = 0.6
) -> list[str]:
    """
    Selecciona el top (proporcion) de oraciones y las devuelve
    en su orden original (estrategia greedy).
    """
    n = max(1, math.ceil(len(oraciones_originales) * proporcion))
    top = {r["oracion"] for r in oraciones_puntuadas[:n]}
    return [o for o in oraciones_originales if o in top]

# Conteo de frecuencias, grafo de co-ocurrencia y puntaje de palabras.

from collections import Counter
from src.preprocesamiento import normalizar, tokenizar, eliminar_stopwords


def contar_frecuencias(tokens: list[str]) -> dict[str, int]:
    """Devuelve {palabra: conteo} ordenado de mayor a menor."""
    return dict(Counter(tokens).most_common())


def construir_grafo(oraciones: list[str]) -> dict[str, set]:
    """
    Grafo de co-ocurrencia como lista de adyacencia.
    Dos palabras se conectan si aparecen en la misma oración.
    """
    grafo: dict[str, set] = {}

    for oracion in oraciones:
        palabras = eliminar_stopwords(tokenizar(normalizar(oracion)))

        for p in palabras:
            grafo.setdefault(p, set())

        for i in range(len(palabras)):
            for j in range(i + 1, len(palabras)):
                grafo[palabras[i]].add(palabras[j])
                grafo[palabras[j]].add(palabras[i])

    return grafo


def puntuar_palabras(
    frecuencias: dict[str, int],
    grafo: dict[str, set]
) -> dict[str, int]:
    """
    score(palabra) = frecuencia + número de conexiones en el grafo.
    Devuelve diccionario ordenado de mayor a menor.
    """
    puntajes = {
        p: frecuencias[p] + len(grafo.get(p, set()))
        for p in frecuencias
    }
    return dict(sorted(puntajes.items(), key=lambda x: x[1], reverse=True))

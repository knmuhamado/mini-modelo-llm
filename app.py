# Servidor Flask local — corre en http://localhost:5000

import json
from flask import Flask, render_template, request, jsonify, Response

from src.preprocesamiento import preprocesar
from src.frecuencias_grafo import contar_frecuencias, construir_grafo, puntuar_palabras
from src.resumen import puntuar_oraciones, generar_resumen

app = Flask(__name__, template_folder="src/templates")


def _ejecutar_pipeline(texto: str, proporcion: float = 0.6) -> dict:
    """Corre el pipeline completo y devuelve todos los datos serializables."""
    datos = preprocesar(texto)
    frecuencias = contar_frecuencias(datos["tokens_limpios"])
    grafo = construir_grafo(datos["oraciones"])
    puntajes = puntuar_palabras(frecuencias, grafo)
    oraciones_puntuadas = puntuar_oraciones(datos["oraciones"], puntajes)
    resumen = generar_resumen(oraciones_puntuadas, datos["oraciones"], proporcion)

    # Grafo serializable (sets → listas ordenadas)
    grafo_serial = {k: sorted(v) for k, v in grafo.items()}

    # Nodos y aristas para el canvas visual
    nodos = list(grafo.keys())
    aristas = [[a, b] for a in nodos for b in grafo[a] if a < b]

    return {
        "oraciones_originales": datos["oraciones"],
        "normalizado": datos["normalizado"],
        "tokens_todos": datos["tokens_todos"],
        "tokens_limpios": datos["tokens_limpios"],
        "frecuencias": frecuencias,
        "grafo": grafo_serial,
        "grafo_nodos": nodos,
        "grafo_aristas": aristas,
        "puntajes_palabras": puntajes,
        "oraciones_puntuadas": [
            {"oracion": o["oracion"], "score": o["score"], "palabras_clave": o["palabras_clave"]}
            for o in oraciones_puntuadas
        ],
        "resumen": resumen,
        "proporcion": proporcion,
    }


def _stream_consola(texto: str, proporcion: float = 0.6):
    """Genera el pipeline línea a línea para Server-Sent Events."""

    def emit(line: str):
        return f"data: {json.dumps(line)}\n\n"

    SEP = "─" * 56

    datos = preprocesar(texto)
    frecuencias = contar_frecuencias(datos["tokens_limpios"])
    grafo = construir_grafo(datos["oraciones"])
    puntajes = puntuar_palabras(frecuencias, grafo)
    oraciones_puntuadas = puntuar_oraciones(datos["oraciones"], puntajes)
    resumen = generar_resumen(oraciones_puntuadas, datos["oraciones"], proporcion)

    yield emit("")
    yield emit("Mini Modelo LLM  —  Pipeline iniciado")
    yield emit(SEP)

    # Pasos 1-2
    yield emit("")
    yield emit("Pasos 1-2: Preprocesamiento")
    yield emit(SEP)
    yield emit(f"Normalizado:  {datos['normalizado']}")
    yield emit(f"Tokens totales ({len(datos['tokens_todos'])}):  {datos['tokens_todos']}")
    yield emit(f"Sin stopwords ({len(datos['tokens_limpios'])}):  {datos['tokens_limpios']}")

    # Paso 3
    yield emit("")
    yield emit("Paso 3: Frecuencias de palabras")
    yield emit(SEP)
    max_f = max(frecuencias.values(), default=1)
    for palabra, frec in frecuencias.items():
        barra = "█" * int(frec / max_f * 18)
        yield emit(f"  {palabra:<20} {frec:>5}  {barra}")

    # Paso 4
    yield emit("")
    yield emit("Paso 4: Grafo de co-ocurrencia")
    yield emit(SEP)
    for nodo, vecinos in grafo.items():
        vs = ", ".join(sorted(vecinos)) if vecinos else "—"
        yield emit(f"  {nodo:<18} → [{vs}]")

    # Paso 5
    yield emit("")
    yield emit("Paso 5: Puntaje de palabras (freq + conexiones)")
    yield emit(SEP)
    max_s = max(puntajes.values(), default=1)
    for palabra, score in list(puntajes.items())[:10]:
        barra = "█" * int(score / max_s * 18)
        yield emit(f"  {palabra:<20} {score:>6}  {barra}")

    # Paso 6
    yield emit("")
    yield emit("Paso 6: Puntaje de oraciones")
    yield emit(SEP)
    for i, item in enumerate(oraciones_puntuadas, 1):
        yield emit(f"  #{i} (score: {item['score']})  {item['oracion']}")
        yield emit(f"     Claves: {item['palabras_clave']}")

    # Paso 7
    yield emit("")
    yield emit("Paso 7: Resumen final")
    yield emit(SEP)
    for i, oracion in enumerate(resumen, 1):
        yield emit(f"  {i}. {oracion}.")
    yield emit("")
    yield emit(SEP)
    yield emit("  Pipeline completado.")
    yield emit(SEP)
    yield "data: __DONE__\n\n"


# Rutas

@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/resumir", methods=["POST"])
def api_resumir():
    body = request.get_json(force=True)
    texto = body.get("texto", "").strip()
    proporcion = float(body.get("proporcion", 0.6))
    if not texto:
        return jsonify({"error": "Texto vacío"}), 400
    try:
        return jsonify(_ejecutar_pipeline(texto, proporcion))
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/api/consola")
def api_consola():
    texto = request.args.get("texto", "").strip()
    proporcion = float(request.args.get("proporcion", 0.6))
    if not texto:
        return Response("data: Error: texto vacío\n\n", mimetype="text/event-stream")
    return Response(
        _stream_consola(texto, proporcion),
        mimetype="text/event-stream",
        headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"},
    )


if __name__ == "__main__":
    print("\n  Mini Modelo LLM")
    print("  Servidor en http://localhost:5000\n")
    app.run(debug=False, port=5000)
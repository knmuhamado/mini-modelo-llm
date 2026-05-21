# Mini Modelo LLM

Sistema de resumen extractivo de texto construido con estructuras de datos clásicas (arreglos, matrices y grafos). Sin librerías de IA externas.

## Estructura del proyecto

```
mini_llm/
├── main.py                        ← punto de entrada
├── app.py                         ← servidor Flask y pipeline
├── requirements.txt
└── src/
    ├── preprocesamiento.py        ← normalización, tokenización, stopwords
    ├── frecuencias_grafo.py       ← frecuencias, grafo de co-ocurrencia, puntaje
    ├── resumen.py                 ← puntuación de oraciones y resumen greedy
    ├── visualizacion_consola.py   ← salida en terminal
    └── templates/
        └── index.html             ← portada y app web
```

## Instalación y ejecución

**Requisitos:** Python 3.10 o superior.

```bash
# 1. Clonar o descomprimir el proyecto
cd mini_llm

# 2. Instalar dependencia
pip install -r requirements.txt

# 3. Correr el servidor
python main.py

# 4. Abrir en el navegador
#    http://localhost:5000
```

## Uso

1. Escribe o pega un texto en español en el campo de entrada.
2. Ajusta la proporción de oraciones a incluir en el resumen (slider).
3. Haz clic en **Resumir** (modo visual) o **Ejecutar en consola** (modo terminal).
4. El sistema muestra cada paso del pipeline: normalización, tokens, frecuencias, grafo, puntajes y resumen final.

## Pipeline (pasos)

| Paso | Módulo | Descripción |
|------|--------|-------------|
| 1-2 | `preprocesamiento.py` | Normalización y tokenización |
| 3   | `preprocesamiento.py` | Eliminación de stopwords |
| 4   | `frecuencias_grafo.py` | Conteo de frecuencias (arreglo 2D) |
| 5   | `frecuencias_grafo.py` | Grafo de co-ocurrencia (lista de adyacencia) |
| 6   | `frecuencias_grafo.py` | Puntaje de palabras: `score = freq + conexiones` |
| 7   | `resumen.py` | Puntuación de oraciones (suma de puntajes) |
| 8   | `resumen.py` | Selección greedy y orden original |

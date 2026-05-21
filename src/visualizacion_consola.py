# Visualización del pipeline en consola.

SEP = "─" * 55


def _titulo(texto: str) -> None:
    print(f"\n{SEP}\n  {texto}\n{SEP}")


def mostrar_preprocesamiento(datos: dict) -> None:
    """Imprime texto normalizado y tokens."""
    _titulo("Pasos 1-2: Preprocesamiento")
    print(f"\nNormalizado:\n   {datos['normalizado']}")
    print(f"\nTokens totales ({len(datos['tokens_todos'])}):\n   {datos['tokens_todos']}")
    print(f"\nSin stopwords ({len(datos['tokens_limpios'])}):\n   {datos['tokens_limpios']}")


def mostrar_frecuencias(frecuencias: dict[str, int]) -> None:
    """Tabla de frecuencias con barra de distribución."""
    _titulo("Paso 3: Frecuencias de palabras")
    print(f"\n{'Palabra':<20} {'Frec':>5}  Barra")
    print("─" * 45)
    max_f = max(frecuencias.values(), default=1)
    for palabra, frec in frecuencias.items():
        barra = "█" * int(frec / max_f * 20)
        print(f"  {palabra:<18} {frec:>5}  {barra}")


def mostrar_grafo(grafo: dict[str, set]) -> None:
    """Lista de adyacencia del grafo de co-ocurrencia."""
    _titulo("Pasos 4-5: Grafo de co-ocurrencia")
    for nodo, vecinos in grafo.items():
        vs = ", ".join(sorted(vecinos)) if vecinos else "(sin conexiones)"
        print(f"  {nodo:<18} → [{vs}]")


def mostrar_puntajes(puntajes: dict[str, int]) -> None:
    """Top 10 palabras por puntaje (freq + conexiones)."""
    _titulo("Paso 6: Puntaje de palabras")
    print(f"\n{'Palabra':<20} {'Score':>6}  Barra")
    print("─" * 45)
    max_s = max(puntajes.values(), default=1)
    for palabra, score in list(puntajes.items())[:10]:
        barra = "█" * int(score / max_s * 20)
        print(f"  {palabra:<18} {score:>6}  {barra}")


def mostrar_oraciones_puntuadas(oraciones: list[dict]) -> None:
    """Muestra cada oración con su score y palabras clave."""
    _titulo("Paso 7: Puntaje de oraciones")
    for i, item in enumerate(oraciones, 1):
        print(f"\n  #{i} (score: {item['score']})")
        print(f"     {item['oracion']}")
        print(f"     Claves: {item['palabras_clave']}")


def mostrar_resumen(resumen: list[str]) -> None:
    """Imprime las oraciones seleccionadas como resumen final."""
    _titulo("Paso 8: Resumen final")
    print()
    for i, oracion in enumerate(resumen, 1):
        print(f"  {i}. {oracion}.")
    print()

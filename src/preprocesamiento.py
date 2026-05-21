# Preprocesamiento de texto: normalización, tokenización y stopwords.

import re
import unicodedata

STOPWORDS = {
    "los", "la", "las", "el", "un", "una", "unos", "unas",
    "y", "o", "e", "u", "ni", "pero", "sino", "aunque", "porque",
    "que", "si", "cuando", "donde",
    "en", "de", "a", "por", "para", "con", "sin", "sobre", "entre",
    "desde", "hasta", "hacia", "ante", "bajo", "tras",
    "son", "es", "fue", "ser", "estar", "han", "ha", "hay",
    "tiene", "tienen", "era", "eran",
    "se", "me", "te", "le", "nos", "lo", "les", "del", "al",
    "su", "sus", "mi", "mis", "tu", "tus",
    "mas", "muy", "ya", "no", "si", "tambien"
}


def normalizar(texto: str) -> str:
    """Minúsculas, sin tildes, sin puntuación."""
    texto = texto.lower()
    texto = unicodedata.normalize("NFD", texto)
    texto = "".join(c for c in texto if unicodedata.category(c) != "Mn")
    texto = re.sub(r"[^a-z0-9\s]", " ", texto)
    return re.sub(r"\s+", " ", texto).strip()


def tokenizar(texto: str) -> list[str]:
    """Divide el texto en lista de palabras."""
    return [p for p in texto.split() if p]


def eliminar_stopwords(tokens: list[str]) -> list[str]:
    """Filtra stopwords y tokens de un solo carácter."""
    return [t for t in tokens if t not in STOPWORDS and len(t) > 1]


def obtener_oraciones(texto: str) -> list[str]:
    """Divide el texto en oraciones por '.', '!' o '?'."""
    partes = re.split(r"[.!?]+", texto)
    return [o.strip() for o in partes if len(o.strip()) > 3]


def preprocesar(texto: str) -> dict:
    """Pipeline completo: devuelve oraciones, tokens y versión normalizada."""
    oraciones = obtener_oraciones(texto)
    normalizado = normalizar(texto)
    tokens_todos = tokenizar(normalizado)
    tokens_limpios = eliminar_stopwords(tokens_todos)
    return {
        "oraciones": oraciones,
        "normalizado": normalizado,
        "tokens_todos": tokens_todos,
        "tokens_limpios": tokens_limpios,
    }

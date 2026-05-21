# Punto de entrada — ejecuta el servidor Flask.
# Uso: python main.py

from app import app

if __name__ == "__main__":
    print("\n  Mini Modelo LLM")
    print("  Abre http://localhost:5000 en tu navegador\n")
    app.run(debug=False, port=5000)

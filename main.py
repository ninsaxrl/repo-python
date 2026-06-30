"""Aplicación básica en Flask."""

from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    """Retorna el mensaje principal."""
    return "Hola mundo desde Python"


@app.route("/health")
def health():
    """Retorna el estado de salud de la aplicación."""
    return {"status": "ok", "message": "Python funcionando"}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

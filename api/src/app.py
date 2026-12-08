import json
import os
from pathlib import Path

from flask import Flask, jsonify, request


def load_config():
    config_path = Path(os.getenv("CONFIG_PATH", "/app/config/catalogo_config.json"))
    if not config_path.exists():
        config_path = Path(__file__).resolve().parents[2] / "config" / "catalogo_config.json"
    with config_path.open(encoding="utf-8") as config_file:
        return json.load(config_file)


config = load_config()
app = Flask(__name__)

DOCUMENTOS = config.get("documentos", [])


@app.get("/health")
def health():
    return jsonify({"status": "ok", "service": os.getenv("SERVICE_NAME", "api-catalogo")}), 200


@app.get("/api/documentos")
def documentos():
    categoria = request.args.get("categoria")
    resultado = DOCUMENTOS
    if categoria and categoria.lower() != "todos":
        resultado = [
            documento for documento in DOCUMENTOS
            if documento.get("categoria", "").lower() == categoria.lower()
        ]
    return jsonify(resultado), 200


@app.get("/api/categorias")
def categorias():
    categorias_disponibles = sorted({documento["categoria"] for documento in DOCUMENTOS})
    return jsonify(categorias_disponibles), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("API_PORT", "5000")))

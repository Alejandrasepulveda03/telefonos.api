import json
from pathlib import Path

from flask import Flask, jsonify

# Creación de la aplicación Flask
app = Flask(__name__)

@app.route('/', methods=['GET'])
def home():
    return "Bienvenido a la API de suplementos"

@app.route('/suplementos', methods=['GET'])
def obtener_suplementos():
    ruta_archivo = Path(__file__).resolve().parent / "data" / "datos_suplementos.json"
    with ruta_archivo.open(encoding="utf-8") as archivo:
        datos_suplementos = json.load(archivo)

    return jsonify(datos_suplementos)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
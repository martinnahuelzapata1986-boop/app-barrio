import os
from flask import Flask, jsonify

app = Flask(__name__)

# Una lista de productos de prueba para simular nuestra base de datos
productos_prueba = [
    {"id": 1, "nombre": "Yerba Mate 500g", "precio": 2500},
    {"id": 2, "nombre": "Leche Entera 1L", "precio": 1200},
    {"id": 3, "nombre": "Azúcar Ledesma 1kg", "precio": 1100}
]

@app.route('/')
def inicio():
    return "<h1>¡La app de comercios de Nahuel está online!</h1><p>Próximamente: Catálogo completo.</p>"

@app.route('/api/productos')
def obtener_productos():
    return jsonify(productos_prueba)

# ESTO ES LO QUE CORRIGE EL REINICIO EN RENDER:
if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=True)

import os
from flask import Flask, jsonify, render_template  # <--- Sumamos render_template acá

app = Flask(__name__)

# Tu lista de productos de prueba (nuestra base de datos provisoria)
productos_prueba = [
    {"id": 1, "nombre": "Yerba Mate 500g", "precio": 2500},
    {"id": 2, "nombre": "Leche Entera 1L", "precio": 1200},
    {"id": 3, "nombre": "Azúcar Ledesma 1kg", "precio": 1100}
]

# Tu ruta de inicio de siempre
@app.route('/')
def inicio():
    return "<h1>¡La app de comercios de Nahuel está online!</h1><p>Próximamente: Catálogo completo.</p>"

# Tu ruta API que devuelve el JSON de siempre
@app.route('/api/productos')
def obtener_productos():
    return jsonify(productos_prueba)

# NUEVA RUTA: Esta es la que creamos hoy para ver el diseño con Bootstrap
@app.route('/productos')
def productos():
    # Flask va a buscar el archivo 'productos.html' adentro de la carpeta 'templates'
    return render_template('productos.html')

# CONFIGURACIÓN DE RENDER (Intacta, como la tenías vos)
if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=True)

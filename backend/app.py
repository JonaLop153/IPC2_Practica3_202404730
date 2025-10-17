# backend-flask/app.py
from flask import Flask, request, jsonify
import json
import os

app = Flask(__name__)
INVENTARIO_FILE = 'inventario.json'

def load_inventario():
    if not os.path.exists(INVENTARIO_FILE):
        return []
    with open(INVENTARIO_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)

def save_inventario(data):
    with open(INVENTARIO_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

@app.route('/')
def index():
    return "API de Supermercado - Flask"

@app.route('/api/productos', methods=['GET'])
def get_productos():
    return jsonify(load_inventario()), 200

@app.route('/api/productos/<int:producto_id>', methods=['GET'])
def get_producto(producto_id):
    productos = load_inventario()
    producto = next((p for p in productos if p['id'] == producto_id), None)
    if producto:
        return jsonify(producto), 200
    return jsonify({'error': 'Producto no encontrado'}), 404

@app.route('/api/productos', methods=['POST'])
def create_producto():
    data = request.get_json()
    required = ['nombre', 'categoria', 'descripcion', 'precio', 'cantidad_en_stock']
    for field in required:
        if field not in data:
            return jsonify({'error': f'Campo "{field}" es requerido'}), 400

    productos = load_inventario()
    new_id = max([p['id'] for p in productos], default=0) + 1
    nuevo = {
        'id': new_id,
        'nombre': data['nombre'],
        'categoria': data['categoria'],
        'descripcion': data['descripcion'],
        'precio': float(data['precio']),
        'cantidad_en_stock': int(data['cantidad_en_stock']),
        'fecha_vencimiento': data.get('fecha_vencimiento', 'N/A')
    }
    productos.append(nuevo)
    save_inventario(productos)
    return jsonify(nuevo), 201

@app.route('/api/productos/<int:producto_id>', methods=['PUT'])
def update_producto(producto_id):
    data = request.get_json()
    productos = load_inventario()
    producto = next((p for p in productos if p['id'] == producto_id), None)
    if not producto:
        return jsonify({'error': 'Producto no encontrado'}), 404

    for key in ['nombre', 'categoria', 'descripcion', 'precio', 'cantidad_en_stock', 'fecha_vencimiento']:
        if key in data:
            producto[key] = data[key]
    save_inventario(productos)
    return jsonify(producto), 200

@app.route('/api/productos/<int:producto_id>', methods=['DELETE'])
def delete_producto(producto_id):
    productos = load_inventario()
    producto = next((p for p in productos if p['id'] == producto_id), None)
    if not producto:
        return jsonify({'error': 'Producto no encontrado'}), 404
    productos.remove(producto)
    save_inventario(productos)
    return jsonify({'message': 'Producto eliminado'}), 200

if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=5000)
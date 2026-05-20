from flask import Flask, jsonify, request
from flask_cors import cross_origin, CORS

app = Flask(__name__)
CORS(app,origins=["http://localhost:4200","http://127.0.0.1:4200"], methods=['get','post','delete','put','patch'])       #global 
products = [
    {'id': 1, 'description': "iPhone", 'manufacturingYear': "2026", 'in_stock':"Yes"},
    {'id': 2, 'description': "Smart watch", 'manufacturingYear': "2025", 'in_stock':"Yes"},
    {'id': 3, 'description': "Mac book", 'manufacturingYear': "2025", 'in_stock':"No"}
    ]

@app.route('/products', methods=['GET'])
# @cross_origin(origins=["http://localhost:4200"])
def getAllProducts():
    # return jsonify({"Products": products})
    return products

@app.route('/products/<int:id>', methods=['GET'])
# @cross_origin(origins=["http://localhost:4200"])    
def getProductById(id):
    for product in products:
        if product['id']==id:
            #  return jsonify(product) 
            return product
    # return jsonify({"error": "Product not found"}), 404    
    return {}

# @app.route('/products/<int:id>/<string:description>/<string:manufacturingYear>/<string:in_stock>', methods=['POST'])
# def addProduct(id, description, manufacturingYear, in_stock):
#     product = {"id": id, "description": description, "manufacturingYear": manufacturingYear, "in_stock": in_stock}
#     products.append(product)
#     return jsonify(product), 201

@app.route('/products', methods=['post'])
def addProduct():
    data=request.get_json()
    product={"id":data.get('id'),"description":data.get('description'),"manufacturingYear":data.get('manufacturingYear'),"in_stock":data.get('in_stock')}
    products.append(product)
    return jsonify(product)

@app.route('/products/<int:id>', methods=['delete'])
def deleteProduct(id):
    for product in products:
        if product['id']==id:
            products.remove(product)
            return f'Product deleted'
    return f"Product not found"    

@app.route('/products/<int:id>', methods=['patch'])
def editProductDescription(id):
    for product in products:
        if product['id']==id:
            product['description']=request.get_json().get('description')
            return f'Product edited'
    return f"Product not found"    

@app.route('/products', methods=['PUT'])
def replaceProduct():
    data = request.get_json()
    for product in products:
        if product['id']==data.get('id'):
            product['description']=data.get('description')
            product['manufacturingYear']=data.get('manufacturingYear')
            product['in_stock']=data.get('in_stock')
            return f'Product replaced'
    return f"Product not found"    

if __name__ == '__main__':
    app.run(debug=True, port=9000, host='0.0.0.0')
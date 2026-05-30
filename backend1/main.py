from flask import Flask, jsonify
import socket

app = Flask(__name__)

products = [
    {"id": 1, "name": "Laptop", "price": 12000000},
    {"id": 2, "name": "Mouse", "price": 150000},
    {"id": 3, "name": "Keyboard", "price": 350000}
]

@app.route("/")
def home():
    return jsonify({
        "server": "Server 1 - TokoKita",
        "hostname": socket.gethostname()
    })

@app.route("/products")
def products_endpoint():
    return jsonify(products)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
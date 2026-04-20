from flask import Flask, jsonify

app = Flask(__name__)

books = [
    {"id": 1, "title": "Madol Doova", "price": 500},
    {"id": 2, "title": "Gamperaliya", "price": 850}
]

@app.route('/books', methods=['GET'])
def get_books():
    return jsonify({"service": "Book Service", "data": books})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)
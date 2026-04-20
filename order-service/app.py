from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/orders', methods=['GET'])
def get_orders():
    # මෙතනදී සරලව message එකක් පමණක් පෙන්වයි
    return jsonify({"service": "Order Service", "message": "No orders yet!"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5002)
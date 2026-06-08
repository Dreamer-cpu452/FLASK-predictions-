import requests
from flask import Flask, render_template, jsonify, request
from database.db import db
from routes.customer_routes import customer_bp

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///customers.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

app.register_blueprint(customer_bp)

with app.app_context():
    db.create_all()

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict_customer", methods=["POST"])
def predict_customer():

    data = request.json

    response = requests.post(
        "http://127.0.0.1:8000/predict",
        json={
            "age": int(data["age"]),
            "income": int(data["income"]),
            "purchase_count": int(data["purchase_count"])
        }
    )

    return jsonify(response.json())


if __name__ == "__main__":
    app.run(debug=True)
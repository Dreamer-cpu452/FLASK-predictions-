from flask import Blueprint, request, jsonify
from models.customer import Customer
from database.db import db

customer_bp = Blueprint("customer_bp", __name__)

# Get all customers
@customer_bp.route("/customers", methods=["GET"])
def get_customers():

    customers = Customer.query.all()

    return jsonify([c.to_dict() for c in customers])


# Add customer
@customer_bp.route("/customers", methods=["POST"])
def add_customer():

    data = request.json

    customer = Customer(
        name=data["name"],
        email=data["email"],
        age=data["age"],
        income=data["income"],
        purchase_count=data["purchase_count"],
        city=data["city"]
    )

    db.session.add(customer)
    db.session.commit()

    return jsonify({"message": "Customer Added"})


# Delete customer
@customer_bp.route("/customers/<int:id>", methods=["DELETE"])
def delete_customer(id):

    customer = Customer.query.get(id)

    if not customer:
        return jsonify({"message":"Customer Not Found"}),404

    db.session.delete(customer)
    db.session.commit()

    return jsonify({"message":"Deleted Successfully"})


# Update customer
@customer_bp.route("/customers/<int:id>", methods=["PUT"])
def update_customer(id):

    customer = Customer.query.get(id)

    if not customer:
        return jsonify({"message":"Customer Not Found"}),404

    data = request.json

    customer.name = data["name"]
    customer.email = data["email"]
    customer.city = data["city"]

    db.session.commit()

    return jsonify({"message":"Updated Successfully"})
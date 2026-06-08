from database.db import db

class Customer(db.Model):

    __tablename__ = "customers"

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(100), nullable=False)

    email = db.Column(db.String(120), unique=True)

    age = db.Column(db.Integer)

    income = db.Column(db.Float)

    purchase_count = db.Column(db.Integer)

    city = db.Column(db.String(100))

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email,
            "age": self.age,
            "income": self.income,
            "purchase_count": self.purchase_count,
            "city": self.city
        }
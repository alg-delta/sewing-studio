from flask_sqlalchemy import SQLAlchemy
db = SQLAlchemy()
class B(db.Model):
    id = db.Column(db.Integer,primary_key=True)

    name = db.Column(db.String(100), nullable=False)

    description = db.Column(db.String(255), nullable=True)

    image = db.Column(db.String(255), nullable=False)

class Main(db.Model):
    id = db.Column(db.Integer,primary_key=True)

    name = db.Column(db.String(100), nullable=False)

    image = db.Column(db.String(255), nullable=False)

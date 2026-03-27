from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    location = db.Column(db.String(100))
    income = db.Column(db.Integer)
    family_size = db.Column(db.Integer)
    employment_status = db.Column(db.String(50))
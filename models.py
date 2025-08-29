from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from flask import Flask
db = SQLAlchemy()
from datetime import datetime, timezone

class Plant(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(150), unique=True, nullable=False)
    image = db.Column(db.String(255), nullable=False)
    type = db.Column(db.String, nullable=False, default="غير مصنف")
    description = db.Column(db.Text, nullable=False)
    is_approved = db.Column(db.Boolean, default=False)

    def repr(self):
        return f"<Plant {self.name}>"



class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(150), nullable=False)
    email = db.Column(db.String(150), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)
    account_type = db.Column(db.String(50), nullable=False)
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))



class ExpertContent(db.Model):
    content_id = db.Column(db.Integer, primary_key=True)
    expert_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    content = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))

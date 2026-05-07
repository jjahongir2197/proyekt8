from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime, timedelta

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///subs.db'
db = SQLAlchemy(app)

class Subscription(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(db.Integer)

    start_date = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    end_date = db.Column(db.DateTime)

    active = db.Column(db.Boolean, default=True)

def create_subscription(user_id, days):
    sub = Subscription(
        user_id=user_id,
        end_date=datetime.utcnow() + timedelta(days=days)
    )

    db.session.add(sub)
    db.session.commit()

with app.app_context():
    db.create_all()

    create_subscription(1, 30)

    subs = Subscription.query.all()

    for s in subs:
        print(s.user_id, s.end_date)

from flask import Flask, render_template
from werkzeug.security import generate_password_hash, check_password_hash

from models.model import *

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///placement.db'
app.secret_key = 'nitil poddar'

db.init_app(app)

with app.app_context():

    db.create_all()

    check_admin = User.query.filter_by(email='admin@gmail.com', role='admin').first()

    if not check_admin:
        user = User(email='admin@gmail.com', password_hash=generate_password_hash('1234'), role='admin')
        db.session.add(user)
        db.session.commit()
        print('This is the first run of the app and admin has been created programatically')


@app.route('/')
def index():

    return render_template('index.html')

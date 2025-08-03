
from flask import Flask
from app.db import db, init_db
from app.routes.user_routes import user_bp
from app.routes.item_routes import item_bp
from app.routes.conversation_routes import conversation_bp
from app.routes.transaction_routes import transaction_bp
import sys
import os

app = Flask(__name__)
basedir = os.path.abspath(os.path.dirname(__file__))

app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql://flaskuser:flaskpass@localhost/transacciones'
#app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///flask_api.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

app.register_blueprint(user_bp)
app.register_blueprint(item_bp)
app.register_blueprint(conversation_bp)
app.register_blueprint(transaction_bp)

with app.app_context():
    init_db()

if __name__ == "__main__":
    app.run(debug=True)


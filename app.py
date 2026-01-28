from flask import Flask
from config import Config
from models import db
from routes import api, ui

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)

app.register_blueprint(api)
app.register_blueprint(ui)

with app.app_context():
    db.create_all()

if __name__ == '__main__':
    app.run(debug=True)


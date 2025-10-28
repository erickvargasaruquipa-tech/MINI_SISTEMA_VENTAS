from flask import Flask
from config import Config
from models import db
from ventas import ventas_bp

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)
app.register_blueprint(ventas_bp, url_prefix="/ventas")

@app.route('/')
def index():
    return '<h3>Mini Sistema de Ventas - Ir a <a href="/ventas/">Ventas</a></h3>'

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)

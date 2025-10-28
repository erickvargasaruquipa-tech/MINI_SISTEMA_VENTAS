from models import db

class Venta(db.Model):
    __tablename__ = 'venta'
    id = db.Column(db.Integer, primary_key=True)
    id_cliente = db.Column(db.Integer, db.ForeignKey('cliente.id'))
    fecha = db.Column(db.DateTime, default=db.func.current_timestamp())
    total = db.Column(db.Float)
    cliente = db.relationship('Cliente', backref='ventas')

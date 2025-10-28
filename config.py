import os
basedir = os.path.abspath(os.path.dirname(__file__))

class Config:
    SECRET_KEY = 'cambiar_por_una_clave_segura'
    SQLALCHEMY_DATABASE_URI = 'sqlite:///' + os.path.join(basedir, 'ventas.db')
    SQLALCHEMY_TRACK_MODIFICATIONS = False

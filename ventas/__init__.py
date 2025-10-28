from flask import Blueprint

ventas_bp = Blueprint('ventas', __name__, template_folder='templates')

from . import routes  # noqa: F401

from flask import Blueprint

# On définit le blueprint ici pour qu'il soit accessible par le reste du module
bp = Blueprint('consultations', __name__)

from . import routes
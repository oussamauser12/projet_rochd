# Projetgest/auth/__init__.py
from flask import Blueprint
# Création du Blueprint 'auth' pour les routes de connexion/déconnexion
bp = Blueprint('auth', __name__, url_prefix='/auth')

from . import routes
# Projetgest/main/__init__.py
from flask import Blueprint
# Création du Blueprint 'main' pour les pages principales/accueil
bp = Blueprint('main', __name__)

from . import routes
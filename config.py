#config.py
import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'votre_cle_secrete_tres_complexe_ici' # À changer en production
    
    # ----------------------------------------------------
    # CONFIGURATION MySQL (à adapter à votre environnement)
    # ----------------------------------------------------
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or \
        'mysql+mysqlconnector://root:ossama@localhost/projetgest'
        
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Paramètres pour la pagination (utilisé dans la liste des élèves)
    POSTS_PER_PAGE = 10
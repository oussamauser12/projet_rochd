from flask import Flask
from flask_login import LoginManager
from flask_bootstrap import Bootstrap
from .config import Config
from .models import db, PersonnelMedical

def create_app(config_class=Config):
    app_instance = Flask(__name__)
    app_instance.config.from_object(config_class)
    
    # --- INITIALISATION DES EXTENSIONS ---
    db.init_app(app_instance)
    bootstrap = Bootstrap(app_instance)
    
    login_manager = LoginManager()
    login_manager.init_app(app_instance)
    login_manager.login_view = 'auth.login'
    login_manager.login_message = "Veuillez vous connecter pour accéder à cette page."
    login_manager.login_message_category = "info"

    @login_manager.user_loader
    def load_user(id_personnel):
        return PersonnelMedical.query.get(int(id_personnel))

    # --- ENREGISTREMENT DES BLUEPRINTS ---
    # Nous importons directement depuis les sous-dossiers de Projetgest
    
    # 1. Modules de base
    from .auth import bp as auth_bp
    app_instance.register_blueprint(auth_bp)

    from .main import bp as main_bp
    app_instance.register_blueprint(main_bp)

    # 2. Modules Métier (Chemins directs pour éviter l'ImportError)
    # On importe le 'bp' de chaque dossier et on lui donne un nom unique
    from .eleves.routes import bp as bp_eleves
    from .consultations.routes import bp as bp_soins
    from .agenda.routes import bp as bp_agenda
    from .vaccinations.routes import bp as bp_vaccinations
    
    # Enregistrement des Blueprints avec leurs préfixes
    app_instance.register_blueprint(bp_eleves, url_prefix='/eleves')
    app_instance.register_blueprint(bp_soins, url_prefix='/soins')
    app_instance.register_blueprint(bp_agenda, url_prefix='/agenda')
    app_instance.register_blueprint(bp_vaccinations, url_prefix='/vaccinations')

    # 3. Dossiers Médicaux (si séparés)
    try:
        from .dossiers.routes import bp as bp_dossiers
        app_instance.register_blueprint(bp_dossiers, url_prefix='/dossiers')
    except ImportError:
        pass

    return app_instance
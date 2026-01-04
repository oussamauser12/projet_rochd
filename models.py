from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime

db = SQLAlchemy() 

# =========================================================================
# PERSONNEL MÉDICAL
# =========================================================================
class PersonnelMedical(db.Model, UserMixin):
    __tablename__ = 'PERSONNEL_MEDICAL' 
    
    id_personnel = db.Column(db.Integer, primary_key=True)
    nom = db.Column(db.String(50), nullable=False)
    prenom = db.Column(db.String(50), nullable=False)
    login = db.Column(db.String(50), unique=True, nullable=False) # AJOUTÉ pour l'authentification
    fonction = db.Column(db.Enum('Médecin', 'Infirmier', 'Aide-Soignant'), nullable=False)
    matricule = db.Column(db.String(50), unique=True)
    telephone = db.Column(db.String(20))
    password_hash = db.Column(db.String(256), nullable=False) 

    # Relations
    consultations = db.relationship('Consultation', backref='personnel', lazy='dynamic')
    vaccinations_administrees = db.relationship('Vaccination', backref='personnel', lazy='dynamic')
    
    def get_id(self):
        return str(self.id_personnel)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password) 

    def check_password(self, password):
        return check_password_hash(self.password_hash, password) 

# =========================================================================
# ELEVE
# =========================================================================
class Eleve(db.Model):
    __tablename__ = 'ELEVE'
    
    id_eleve = db.Column(db.Integer, primary_key=True)
    nom = db.Column(db.String(100), nullable=False)
    prenom = db.Column(db.String(100), nullable=False)
    classe = db.Column(db.String(50), nullable=False)
    date_naissance = db.Column(db.Date)
    genre = db.Column(db.Enum('M', 'F')) # Changé 'sexe' en 'genre' pour matcher le SQL
    contact_parent = db.Column(db.String(100))
    
    # Relations
    consultations = db.relationship('Consultation', backref='eleve', lazy='dynamic', cascade="all, delete-orphan")
    vaccinations_eleve = db.relationship('Vaccination', backref='eleve', lazy='dynamic', cascade="all, delete-orphan")
    rendez_vous = db.relationship('RendezVous', backref='eleve', lazy='dynamic', cascade="all, delete-orphan")

# =========================================================================
# CONSULTATION
# =========================================================================
class Consultation(db.Model):
    __tablename__ = 'CONSULTATION'
    
    id_consultation = db.Column(db.Integer, primary_key=True)
    id_eleve = db.Column(db.Integer, db.ForeignKey('ELEVE.id_eleve'), nullable=False)
    id_personnel = db.Column(db.Integer, db.ForeignKey('PERSONNEL_MEDICAL.id_personnel'), nullable=False)
    date_consultation = db.Column(db.Date, nullable=False)
    type_consultation = db.Column(db.Enum('Consultation', 'Urgence', 'Controle'), nullable=False)
    symptomes = db.Column(db.Text)
    diagnostic = db.Column(db.Text)
    decisions = db.Column(db.Enum('Repos', 'Traitement', 'Transfert'), default='Repos')

# =========================================================================
# VACCINATION
# =========================================================================
class Vaccination(db.Model):
    __tablename__ = 'VACCINATION'
    
    id_vaccin = db.Column(db.Integer, primary_key=True)
    id_eleve = db.Column(db.Integer, db.ForeignKey('ELEVE.id_eleve'), nullable=False)
    id_personnel = db.Column(db.Integer, db.ForeignKey('PERSONNEL_MEDICAL.id_personnel'), nullable=False)
    nom_vaccin = db.Column(db.String(100), nullable=False)
    date_vaccin = db.Column(db.Date, nullable=False)
    rappel_necessaire = db.Column(db.Enum('OUI', 'NON'), default='NON')

# =========================================================================
# AGENDA
# =========================================================================
class RendezVous(db.Model):
    __tablename__ = 'RENDEZ_VOUS'
    
    id_rdv = db.Column(db.Integer, primary_key=True)
    id_eleve = db.Column(db.Integer, db.ForeignKey('ELEVE.id_eleve'), nullable=False)
    date_heure = db.Column(db.DateTime, nullable=False)
    motif = db.Column(db.String(255))
    statut = db.Column(db.Enum('Prévu', 'Confirmé', 'Annulé'), default='Prévu')
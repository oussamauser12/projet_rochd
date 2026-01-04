from flask import render_template
from flask_login import login_required
from . import bp # Import de l'instance Blueprint du dossier local
from Projetgest.models import Eleve, Consultation, RendezVous

@bp.route('/')
@bp.route('/index')
@login_required
def index():
    # On récupère quelques compteurs pour le tableau de bord
    stats = {
        'total_eleves': Eleve.query.count(),
        'total_consultations': Consultation.query.count(),
        'rdv_a_venir': RendezVous.query.count()
    }
    return render_template('index=.html', title='Accueil', stats=stats, Eleve=Eleve)
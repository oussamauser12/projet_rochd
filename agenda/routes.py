from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required

from Projetgest.models import RendezVous, Eleve, db
from datetime import datetime
bp = Blueprint('agenda', __name__)
@bp.route('/')
@login_required
def liste_rendez_vous():
    # UX 2025 : On sépare les rendez-vous à venir des passés pour plus de clarté
    maintenant = datetime.now()
    a_venir = RendezVous.query.filter(RendezVous.date_rdv >= maintenant).order_by(RendezVous.date_rdv.asc()).all()
    return render_template('agenda/liste.html', title='Planning Médical', rendez_vous=a_venir)

@bp.route('/planifier', methods=['GET', 'POST'])
@login_required
def planifier_rdv():
    eleves = Eleve.query.order_by(Eleve.nom).all()
    if request.method == 'POST':
        date_str = f"{request.form.get('date')} {request.form.get('heure')}"
        nouveau_rdv = RendezVous(
            id_eleve=request.form.get('id_eleve'),
            date_rdv=datetime.strptime(date_str, '%Y-%m-%d %H:%M'),
            motif=request.form.get('motif'),
            statut='Confirmé'
        )
        db.session.add(nouveau_rdv)
        db.session.commit()
        flash("Rendez-vous programmé avec succès.", "success")
        return redirect(url_for('agenda.liste_rendez_vous'))
    
    return render_template('agenda/formulaire.html', title='Planifier un RDV', eleves=eleves)
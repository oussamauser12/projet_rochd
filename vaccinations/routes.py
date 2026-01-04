from flask import render_template, redirect, url_for, flash, request,Blueprint
from flask_login import login_required

from Projetgest.models import Vaccination, Eleve, db
from datetime import datetime, timedelta
bp = Blueprint('vaccinations', __name__)
@bp.route('/')
@login_required
def liste_vaccinations():
    # UX : On affiche les vaccinations récentes et on pourrait ajouter un filtre "Rappels"
    vaccinations = Vaccination.query.order_by(db.desc(Vaccination.date_administration)).all()
    return render_template('vaccinations/liste.html', title='Suivi Vaccinal', vaccinations=vaccinations)

@bp.route('/enregistrer/<int:id_eleve>', methods=['GET', 'POST'])
@login_required
def ajouter_vaccin(id_eleve):
    eleve = Eleve.query.get_or_404(id_eleve)
    if request.method == 'POST':
        # Calcul automatique du rappel si nécessaire (ex: dans 1 an)
        date_admin = datetime.strptime(request.form.get('date_admin'), '%Y-%m-%d')
        rappel = date_admin + timedelta(days=365) # Logique simplifiée
        
        nouveau_vaccin = Vaccination(
            id_eleve=id_eleve,
            nom_vaccin=request.form.get('nom_vaccin'),
            lot_numero=request.form.get('lot'),
            date_administration=date_admin,
            prochain_rappel=rappel
        )
        db.session.add(nouveau_vaccin)
        db.session.commit()
        flash(f"Vaccination de {eleve.prenom} enregistrée.", "success")
        return redirect(url_for('vaccinations.liste_vaccinations'))
    
    return render_template('vaccinations/formulaire.html', eleve=eleve)
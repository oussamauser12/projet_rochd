from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required

from Projetgest.models import Eleve, DossierMedical, Consultation, db
bp = Blueprint('dossiers', __name__)
@bp.route('/<int:id_eleve>')
@login_required
def voir_dossier(id_eleve):
    # UX : On récupère tout d'un coup pour éviter les chargements multiples
    eleve = Eleve.query.get_or_404(id_eleve)
    dossier = DossierMedical.query.filter_by(id_eleve=id_eleve).first()
    consultations = Consultation.query.filter_by(id_eleve=id_eleve).order_by(Consultation.date_consultation.desc()).all()
    
    return render_template('dossiers/voir.html', 
                           title=f"Dossier de {eleve.prenom}", 
                           eleve=eleve, 
                           dossier=dossier, 
                           consultations=consultations)

@bp.route('/modifier/<int:id_eleve>', methods=['GET', 'POST'])
@login_required
def modifier_dossier(id_eleve):
    dossier = DossierMedical.query.filter_by(id_eleve=id_eleve).first()
    if request.method == 'POST':
        if not dossier:
            dossier = DossierMedical(id_eleve=id_eleve)
            db.session.add(dossier)
        
        dossier.antecedents = request.form.get('antecedents')
        dossier.allergies = request.form.get('allergies')
        dossier.traitements_chroniques = request.form.get('traitements')
        
        db.session.commit()
        flash("Dossier mis à jour.", "success")
        return redirect(url_for('dossiers.voir_dossier', id_eleve=id_eleve))
    
    return render_template('dossiers/formulaire.html', dossier=dossier, id_eleve=id_eleve)
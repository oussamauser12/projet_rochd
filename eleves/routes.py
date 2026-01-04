from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required

from ..models import Eleve, db
from datetime import datetime
bp = Blueprint('eleves', __name__)

@bp.route('/')
@login_required
def liste_eleves():
    # UX : Tri automatique par nom pour faciliter la recherche visuelle
    eleves = Eleve.query.order_by(Eleve.nom).all()
    return render_template('eleves/liste.html', title='Répertoire des Élèves', eleves=eleves)

@bp.route('/ajouter', methods=['GET', 'POST'])
@login_required
def ajouter_eleve():
    if request.method == 'POST':
        try:
            nouvel_eleve = Eleve(
                nom=request.form.get('nom').upper(),
                prenom=request.form.get('prenom').capitalize(),
                date_naissance=datetime.strptime(request.form.get('date_naissance'), '%Y-%m-%d'),
                classe=request.form.get('classe'),
                sexe=request.form.get('sexe'),
                grp_sanguin=request.form.get('grp_sanguin'),
                telephone_parent=request.form.get('telephone_parent')
            )
            db.session.add(nouvel_eleve)
            db.session.commit()
            flash("L'élève a été ajouté avec succès.", "success")
            return redirect(url_for('eleves.liste_eleves'))
        except Exception as e:
            db.session.rollback()
            flash("Erreur lors de l'ajout. Vérifiez les données.", "danger")
    
    return render_template('eleves/formulaire.html', title='Nouvelle Inscription')

@bp.route('/modifier/<int:id>', methods=['GET', 'POST'])
@login_required
def modifier_eleve(id):
    eleve = Eleve.query.get_or_404(id)
    if request.method == 'POST':
        eleve.nom = request.form.get('nom').upper()
        eleve.prenom = request.form.get('prenom').capitalize()
        eleve.classe = request.form.get('classe')
        eleve.telephone_parent = request.form.get('telephone_parent')
        db.session.commit()
        flash("Les modifications ont été enregistrées.", "info")
        return redirect(url_for('eleves.liste_eleves'))
    return render_template('eleves/formulaire.html', title='Modifier le Profil', eleve=eleve)

@bp.route('/supprimer/<int:id>')
@login_required
def supprimer_eleve(id):
    eleve = Eleve.query.get_or_404(id)
    db.session.delete(eleve)
    db.session.commit()
    flash("L'élève a été retiré du système.", "warning")
    return redirect(url_for('eleves.liste_eleves'))
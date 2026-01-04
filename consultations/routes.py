from flask import render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from Projetgest.consultations import bp
from ..models import db, Consultation, Eleve
from datetime import datetime

# ==========================================================
# LECTURE (R de CRUD) - Respect du lien (Eleve <-> Consultation)
# ==========================================================
@bp.route('/')
@login_required
def liste_consultations():
    # On récupère les consultations ordonnées par date
    # SQLAlchemy gère la jointure avec Eleve grâce au backref défini dans le modèle
    consultations = Consultation.query.order_by(Consultation.date_consultation.desc()).all()
    return render_template('consultations/liste.html', consultations=consultations)

# ==========================================================
# CRÉATION (C de CRUD) - Respect des clés étrangères (id_eleve, id_personnel)
# ==========================================================
@bp.route('/nouvelle', methods=['GET', 'POST'])
@login_required
def nouvelle_consultation():
    if request.method == 'POST':
        # 1. Récupération des Identifiants (Clés Étrangères du MCD)
        id_eleve = request.form.get('id_eleve')
        id_personnel = current_user.id_personnel  # Le soignant connecté (Session)

        # 2. Récupération des Attributs de l'entité
        symptomes = request.form.get('motif')
        diagnostic = request.form.get('diagnostic')
        observations = request.form.get('observations')
        
        # 3. Instanciation conforme au MCD
        # Chaque consultation doit obligatoirement être rattachée à un élève ET un personnel
        nouvelle_c = Consultation(
            id_eleve=id_eleve,
            id_personnel=id_personnel,
            date_consultation=datetime.now().date(),
            type_consultation='Consultation', # Valeur ENUM
            symptomes=symptomes,
            diagnostic=f"{diagnostic} | Obs: {observations}",
            decisions='Repos' # Valeur ENUM par défaut
        )

        try:
            db.session.add(nouvelle_c)
            db.session.commit()
            flash("Fiche de consultation enregistrée et liée au dossier de l'élève.", "success")
            return redirect(url_for('consultations.liste_consultations'))
        except Exception as e:
            db.session.rollback()
            flash(f"Erreur d'intégrité de données : {str(e)}", "danger")

    # 4. Chargement des données pour le formulaire (Liste d'entités Élèves)
    eleves = Eleve.query.order_by(Eleve.nom).all()
    return render_template('consultations/formulaire.html', eleves=eleves)
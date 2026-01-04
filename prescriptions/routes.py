from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required

from Projetgest.models import Prescription, Consultation, Medicament, db
bp = Blueprint('prescriptions', __name__)
@bp.route('/nouvelle/<int:id_consultation>', methods=['GET', 'POST'])
@login_required
def ajouter_prescription(id_consultation):
    consultation = Consultation.query.get_or_404(id_consultation)
    # On récupère uniquement les médicaments en stock > 0 pour l'UX
    medicaments_disponibles = Medicament.query.filter(Medicament.quantite_stock > 0).all()
    
    if request.method == 'POST':
        id_med = request.form.get('id_medicament')
        quantite_demandee = 1 # Logique simplifiée : 1 boîte/unité par prescription
        
        medicament = Medicament.query.get(id_med)
        
        if medicament and medicament.quantite_stock >= quantite_demandee:
            # 1. Créer la prescription
            nouvelle_presc = Prescription(
                id_consultation=id_consultation,
                id_medicament=id_med,
                posologie=request.form.get('posologie'),
                duree=request.form.get('duree')
            )
            # 2. Décrémenter le stock (UX Automatisée)
            medicament.quantite_stock -= quantite_demandee
            
            db.session.add(nouvelle_presc)
            db.session.commit()
            flash(f"Prescription validée. Stock mis à jour (-{quantite_demandee}).", "success")
            return redirect(url_for('consultations.liste_consultations'))
        else:
            flash("Erreur : Stock insuffisant pour ce médicament.", "danger")
            
    return render_template('prescriptions/formulaire.html', 
                           consultation=consultation, 
                           medicaments=medicaments_disponibles)
from flask import render_template, redirect, url_for, flash, request
from flask_login import current_user, login_user, logout_user, login_required
from . import bp
from ..models import PersonnelMedical, db

# --- ROUTE /auth/login ---
@bp.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('main.index'))

    if request.method == 'POST':
        # On récupère ce que l'utilisateur a tapé dans le champ 'matricule'
        identifiant_saisi = request.form.get('matricule') 
        password = request.form.get('password')
        remember = True if request.form.get('remember') else False

        # RECHERCHE FLEXIBLE : On cherche si l'identifiant saisi correspond 
        # SOIT au login, SOIT au matricule en base de données.
        user = PersonnelMedical.query.filter(
            (PersonnelMedical.login == identifiant_saisi) | 
            (PersonnelMedical.matricule == identifiant_saisi)
        ).first()

        if user is None or not user.check_password(password):
            flash('Identifiant (Login/Matricule) ou mot de passe invalide.', 'danger')
            return redirect(url_for('auth.login'))
        
        login_user(user, remember=remember)
        
        next_page = request.args.get('next')
        if not next_page or not next_page.startswith('/'):
            next_page = url_for('main.index')
        return redirect(next_page)

    return render_template('auth/login.html', title='Connexion')

# --- ROUTE /auth/logout ---
@bp.route('/logout')
@login_required
def logout():
    logout_user()
    flash('Vous avez été déconnecté.', 'info')
    return redirect(url_for('auth.login'))

# --- ROUTE /auth/creer-utilisateur ---
@bp.route('/creer-utilisateur', methods=['GET', 'POST'])
@login_required
def creer_utilisateur():
    # Sécurité : Seul un médecin peut accéder à cette page (Cohérence avec l'ENUM 'Médecin')
    if current_user.fonction != 'Médecin':
        flash("Accès refusé. Seul un médecin peut créer des comptes.", "danger")
        return redirect(url_for('main.index'))

    if request.method == 'POST':
        nom = request.form.get('nom')
        prenom = request.form.get('prenom')
        login_val = request.form.get('login') # Champ indispensable
        matricule = request.form.get('matricule')
        fonction = request.form.get('fonction') # Doit être 'Médecin', 'Infirmier' ou 'Aide-Soignant'
        telephone = request.form.get('telephone')
        password = request.form.get('password')

        # Vérification des doublons sur login OU matricule
        if PersonnelMedical.query.filter((PersonnelMedical.login == login_val) | (PersonnelMedical.matricule == matricule)).first():
            flash("Cet identifiant ou ce matricule existe déjà.", "danger")
            return redirect(url_for('auth.creer_utilisateur'))

        nouveau_membre = PersonnelMedical(
            nom=nom.upper(),
            prenom=prenom.capitalize(),
            login=login_val,
            matricule=matricule,
            fonction=fonction,
            telephone=telephone
        )
        nouveau_membre.set_password(password)

        try:
            db.session.add(nouveau_membre)
            db.session.commit()
            flash(f"Le compte de {prenom} {nom} a été créé avec succès.", "success")
            return redirect(url_for('main.index'))
        except Exception as e:
            db.session.rollback()
            flash(f"Erreur lors de l'enregistrement : {str(e)}", "danger")

    return render_template('auth/inscription_personnel.html', title='Ajouter Personnel')
from Projetgest.app import create_app
from Projetgest.models import db, PersonnelMedical

app = create_app()

with app.app_context():
    # On cherche l'utilisateur par son login ou matricule
    # Selon votre route, c'est l'un des deux qui sert d'identifiant
    user = PersonnelMedical.query.filter_by(login='aziz').first()
    
    if not user:
        user = PersonnelMedical.query.filter_by(matricule='aziz').first()

    if user:
        # On définit le nouveau mot de passe en clair ici
        user.set_password('nouveau123') 
        db.session.commit()
        print(f"Succès ! Le mot de passe de {user.nom} est maintenant : nouveau123")
    else:
        print("Erreur : Utilisateur 'aziz' non trouvé dans la base de données.")
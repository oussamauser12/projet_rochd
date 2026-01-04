from Projetgest.app import create_app
from Projetgest.models import db, PersonnelMedical

app = create_app()
with app.app_context():
    user = PersonnelMedical(
        nom="ADMIN",
        prenom="Aziz",
        login="aziz",        # <--- Ce que vous taperez dans "Matricule"
        matricule="M001",
        fonction="Médecin",
        telephone="0600000000"
    )
    user.set_password("soleil123") # <--- Votre mot de passe
    db.session.add(user)
    db.session.commit()
    print("Utilisateur créé avec succès !")
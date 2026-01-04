# db_init.py
import sys
import os
from sqlalchemy import text

sys.path.append(os.path.dirname(os.path.abspath(__file__))) 

from Projetgest.app import create_app
from Projetgest.extensions import db
from Projetgest.model_classes import PersonnelMedical 

def initialize_database():
    app = create_app()
    with app.app_context(): 
        print("Nettoyage de la base de données...")
        
        # 1. On force la suppression en ignorant les contraintes de clés étrangères
        db.session.execute(text("SET FOREIGN_KEY_CHECKS = 0;"))
        db.drop_all()
        db.session.execute(text("SET FOREIGN_KEY_CHECKS = 1;"))
        db.session.commit()
        print("Anciennes tables supprimées.")

        # 2. On recrée les tables (cette fois avec la colonne password_hash)
        db.create_all()
        print("Tables recréées avec la nouvelle structure.")

        # 3. Création de l'utilisateur de test
        user_test = PersonnelMedical( 
            nom='Dupont', 
            prenom='Marie', 
            fonction='Medecin', 
            matricule='MED001',
            telephone='0601020304'
        )
        user_test.set_password('motdepasse') 
        
        db.session.add(user_test)
        db.session.commit()
        print("Compte Marie Dupont (MED001) créé avec succès.")

if __name__ == '__main__':
    initialize_database()
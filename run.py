# run.py
# run.py (au niveau de la racine)

from Projetgest.app import create_app

# Crée l'application une seule fois
app = create_app()

if __name__ == '__main__':
    # Nous lançons l'application en utilisant l'instance créée.
    # Flask-SQLAlchemy s'assure que le contexte est activé.
    
    # 🚨 VÉRIFIEZ QUE VOUS N'AVEZ PAS DE LOGIQUE DB.CREATE_ALL() ICI
    # La logique DB doit rester dans db_init.py (ou dans le Flask shell)
    
    app.run(debug=True) 
import pymysql

def get_connection():
    try:
        conn = pymysql.connect(
            host="localhost",
            user="root",
            password="ossama",  # ton mot de passe root
            database="projetgest",
            charset="utf8mb4"
        )
        return conn
    except Exception as e:
        print(f"❌ ERREUR get_connection : {e}")
        return None

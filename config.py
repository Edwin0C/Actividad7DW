import mysql.connector

def conexion():
    """
    Establece conexión a la base de datos MySQL.
    Retorna un objeto de conexión.
    """
    try:
        return mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="agenda_db"
        )
    except mysql.connector.Error as err:
        if err.errno == 2003:
            print("Error: No se puede conectar a MySQL. Asegúrate que XAMPP está corriendo.")
        else:
            print(f"Error de base de datos: {err}")
        raise

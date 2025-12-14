from config import conexion
import re

def validar_email(email):
    """Valida que el email tenga formato correcto."""
    if not email:  # Email es opcional
        return True
    patron = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(patron, email) is not None

def obtener_contactos(usuario_id):
    """Obtiene todos los contactos de un usuario."""
    try:
        conn = conexion()
        cur = conn.cursor(dictionary=True)
        cur.execute("SELECT * FROM contactos WHERE usuario_id = %s ORDER BY fecha_creacion DESC", (usuario_id,))
        data = cur.fetchall()
        cur.close()
        conn.close()
        return data
    except Exception as e:
        print(f"Error al obtener contactos: {e}")
        return []

def agregar_contacto(usuario_id, nombre, correo, telefono, detalle):
    """Agrega un nuevo contacto."""
    if not nombre:
        return False, "El nombre es obligatorio."
    
    if not validar_email(correo):
        return False, "Email inválido."
    
    try:
        conn = conexion()
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO contactos (usuario_id, nombre, correo, telefono, detalle) VALUES (%s, %s, %s, %s, %s)",
            (usuario_id, nombre, correo, telefono, detalle)
        )
        conn.commit()
        cur.close()
        conn.close()
        return True, "Contacto agregado correctamente."
    except Exception as e:
        return False, f"Error al agregar contacto: {str(e)}"

def obtener_contacto(id, usuario_id):
    """Obtiene un contacto específico verificando que pertenece al usuario."""
    try:
        conn = conexion()
        cur = conn.cursor(dictionary=True)
        cur.execute("SELECT * FROM contactos WHERE id=%s AND usuario_id=%s", (id, usuario_id))
        contacto = cur.fetchone()
        cur.close()
        conn.close()
        return contacto
    except Exception as e:
        print(f"Error al obtener contacto: {e}")
        return None

def actualizar_contacto(id, usuario_id, nombre, correo, telefono, detalle):
    """Actualiza un contacto existente."""
    if not nombre:
        return False, "El nombre es obligatorio."
    
    if not validar_email(correo):
        return False, "Email inválido."
    
    try:
        conn = conexion()
        cur = conn.cursor()
        cur.execute(
            "UPDATE contactos SET nombre=%s, correo=%s, telefono=%s, detalle=%s WHERE id=%s AND usuario_id=%s",
            (nombre, correo, telefono, detalle, id, usuario_id)
        )
        conn.commit()
        cur.close()
        conn.close()
        return True, "Contacto actualizado correctamente."
    except Exception as e:
        return False, f"Error al actualizar contacto: {str(e)}"

def eliminar_contacto(id, usuario_id):
    """Elimina un contacto."""
    try:
        conn = conexion()
        cur = conn.cursor()
        cur.execute("DELETE FROM contactos WHERE id=%s AND usuario_id=%s", (id, usuario_id))
        conn.commit()
        cur.close()
        conn.close()
        return True, "Contacto eliminado correctamente."
    except Exception as e:
        return False, f"Error al eliminar contacto: {str(e)}"

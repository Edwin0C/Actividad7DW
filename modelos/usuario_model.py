from config import conexion
from werkzeug.security import generate_password_hash, check_password_hash
import re

def validar_email(email):
    """Valida que el email tenga formato correcto."""
    patron = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(patron, email) is not None

def validar_contrasena(contrasena):
    """Valida que la contraseña tenga mínimo 8 caracteres."""
    return len(contrasena) >= 8

def registrar_usuario(nombre, correo, contrasena):
    """
    Registra un nuevo usuario en la base de datos.
    Retorna True si es exitoso, False si falla.
    """
    # Validaciones
    if not nombre or not correo or not contrasena:
        return False, "Todos los campos son requeridos."
    
    if not validar_email(correo):
        return False, "Email inválido."
    
    if not validar_contrasena(contrasena):
        return False, "La contraseña debe tener al menos 8 caracteres."
    
    # Verificar si el email ya existe
    if obtener_usuario_por_correo(correo):
        return False, "El email ya está registrado."
    
    try:
        conn = conexion()
        cur = conn.cursor()
        hash_pass = generate_password_hash(contrasena)
        cur.execute(
            "INSERT INTO usuarios(nombre, correo, contrasena_hash) VALUES (%s, %s, %s)",
            (nombre, correo, hash_pass)
        )
        conn.commit()
        cur.close()
        conn.close()
        return True, "Usuario registrado correctamente."
    except Exception as e:
        return False, f"Error al registrar: {str(e)}"

def obtener_usuario_por_correo(correo):
    """Obtiene un usuario por su correo."""
    try:
        conn = conexion()
        cur = conn.cursor(dictionary=True)
        cur.execute("SELECT * FROM usuarios WHERE correo = %s", (correo,))
        usuario = cur.fetchone()
        cur.close()
        conn.close()
        return usuario
    except Exception as e:
        print(f"Error al obtener usuario: {e}")
        return None

def obtener_usuario_por_id(usuario_id):
    """Obtiene un usuario por su ID."""
    try:
        conn = conexion()
        cur = conn.cursor(dictionary=True)
        cur.execute("SELECT * FROM usuarios WHERE id = %s", (usuario_id,))
        usuario = cur.fetchone()
        cur.close()
        conn.close()
        return usuario
    except Exception as e:
        print(f"Error al obtener usuario: {e}")
        return None

def verificar_usuario(correo, contrasena):
    """
    Verifica las credenciales del usuario.
    Retorna el usuario si las credenciales son válidas, None si no.
    """
    usuario = obtener_usuario_por_correo(correo)
    if usuario and check_password_hash(usuario['contrasena_hash'], contrasena):
        return usuario
    return None

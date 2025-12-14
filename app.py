from flask import Flask
import os
import sys

# Configurar la ruta del proyecto
project_root = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, project_root)

# Importar controladores
from controladores.usuario_controller import registrar_blueprint as registrar_usuario
from controladores.contactos_controller import registrar_blueprint as registrar_contactos

# Crear aplicación Flask
app = Flask(__name__)

# Configuración de la aplicación
app.config['SECRET_KEY'] = 'tu_clave_secreta_muy_segura_2025'  # Cambiar en producción
app.config['SESSION_TYPE'] = 'filesystem'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Registrar blueprints de controladores
registrar_usuario(app)
registrar_contactos(app)

# Manejador de errores
@app.errorhandler(404)
def no_encontrado(error):
    """Página de error 404."""
    return '''
    <div style="text-align: center; padding: 50px;">
        <h1>❌ 404 - Página No Encontrada</h1>
        <p>La página que buscas no existe.</p>
        <a href="/login">Volver al inicio</a>
    </div>
    ''', 404

@app.errorhandler(500)
def error_servidor(error):
    """Página de error 500."""
    return '''
    <div style="text-align: center; padding: 50px;">
        <h1>❌ 500 - Error del Servidor</h1>
        <p>Ocurrió un error interno. Por favor, intenta más tarde.</p>
        <a href="/login">Volver al inicio</a>
    </div>
    ''', 500

if __name__ == '__main__':
    print("""
    ╔════════════════════════════════════════════════╗
    ║   🗂️  AGENDA DE CONTACTOS - Flask + MySQL     ║
    ║                                                ║
    ║   Servidor iniciando...                        ║
    ║   📍 http://localhost:5000                     ║
    ║                                                ║
    ║   ✅ XAMPP debe ejecutarse, pilas :)    ║
    ║   ✅ Base de datos: agenda_db                 ║
    ║                                                ║
    ╚════════════════════════════════════════════════╝
    """)
    
    # Ejecutar con debug activado para desarrollo
    app.run(
        host='localhost',
        port=5000,
        debug=True,
        use_reloader=True
    )

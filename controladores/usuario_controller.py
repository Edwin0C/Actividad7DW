from flask import render_template, request, redirect, session, flash, url_for
from modelos.usuario_model import registrar_usuario, verificar_usuario

def registrar_blueprint(app):
    """Registra las rutas de autenticación en la app Flask."""
    
    @app.route('/registro', methods=['GET', 'POST'])
    def registro():
        """Ruta para el registro de nuevos usuarios."""
        if 'usuario_id' in session:
            return redirect('/contactos')
        
        if request.method == 'POST':
            nombre = request.form.get('nombre', '').strip()
            correo = request.form.get('correo', '').strip()
            contrasena = request.form.get('contrasena', '')
            
            exitoso, mensaje = registrar_usuario(nombre, correo, contrasena)
            
            if exitoso:
                flash(mensaje, 'success')
                return redirect('/login')
            else:
                flash(mensaje, 'danger')
        
        return render_template('registro.html')

    @app.route('/login', methods=['GET', 'POST'])
    def login():
        """Ruta para el inicio de sesión."""
        if 'usuario_id' in session:
            return redirect('/contactos')
        
        if request.method == 'POST':
            correo = request.form.get('correo', '').strip()
            contrasena = request.form.get('contrasena', '')
            
            usuario = verificar_usuario(correo, contrasena)
            
            if usuario:
                session['usuario_id'] = usuario['id']
                session['nombre'] = usuario['nombre']
                flash(f"Bienvenido, {usuario['nombre']}!", 'success')
                return redirect('/contactos')
            else:
                flash('Email o contraseña incorrectos.', 'danger')
        
        return render_template('login.html')

    @app.route('/salir')
    def salir():
        """Ruta para cerrar sesión."""
        session.clear()
        flash('Sesión cerrada correctamente.', 'info')
        return redirect('/login')
    
    @app.route('/')
    def inicio():
        """Ruta de inicio."""
        if 'usuario_id' in session:
            return redirect('/contactos')
        return redirect('/login')

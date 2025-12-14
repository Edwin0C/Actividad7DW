from flask import render_template, request, redirect, session, flash, url_for
from modelos.contactos_model import obtener_contactos, agregar_contacto, obtener_contacto, actualizar_contacto, eliminar_contacto

def registrar_blueprint(app):
    """Registra las rutas de contactos en la app Flask."""
    
    @app.route('/contactos')
    def contactos():
        """Lista todos los contactos del usuario autenticado."""
        if 'usuario_id' not in session:
            flash('Debes iniciar sesión.', 'warning')
            return redirect('/login')
        
        datos = obtener_contactos(session['usuario_id'])
        return render_template('contactos.html', contactos=datos)

    @app.route('/contactos/agregar', methods=['GET', 'POST'])
    def agregar():
        """Agrega un nuevo contacto."""
        if 'usuario_id' not in session:
            flash('Debes iniciar sesión.', 'warning')
            return redirect('/login')
        
        if request.method == 'POST':
            nombre = request.form.get('nombre', '').strip()
            correo = request.form.get('correo', '').strip()
            telefono = request.form.get('telefono', '').strip()
            detalle = request.form.get('detalle', '').strip()
            
            exitoso, mensaje = agregar_contacto(
                session['usuario_id'], nombre, correo, telefono, detalle
            )
            
            if exitoso:
                flash(mensaje, 'success')
                return redirect('/contactos')
            else:
                flash(mensaje, 'danger')
        
        return render_template('formulario_contacto.html', accion='Agregar', contacto=None)

    @app.route('/contactos/editar/<int:id>', methods=['GET', 'POST'])
    def editar(id):
        """Edita un contacto existente."""
        if 'usuario_id' not in session:
            flash('Debes iniciar sesión.', 'warning')
            return redirect('/login')
        
        # Verificar que el contacto existe y pertenece al usuario
        contacto = obtener_contacto(id, session['usuario_id'])
        if not contacto:
            flash('Contacto no encontrado.', 'danger')
            return redirect('/contactos')
        
        if request.method == 'POST':
            nombre = request.form.get('nombre', '').strip()
            correo = request.form.get('correo', '').strip()
            telefono = request.form.get('telefono', '').strip()
            detalle = request.form.get('detalle', '').strip()
            
            exitoso, mensaje = actualizar_contacto(
                id, session['usuario_id'], nombre, correo, telefono, detalle
            )
            
            if exitoso:
                flash(mensaje, 'success')
                return redirect('/contactos')
            else:
                flash(mensaje, 'danger')
        
        return render_template('formulario_contacto.html', accion='Editar', contacto=contacto)

    @app.route('/contactos/eliminar/<int:id>')
    def eliminar(id):
        """Elimina un contacto."""
        if 'usuario_id' not in session:
            flash('Debes iniciar sesión.', 'warning')
            return redirect('/login')
        
        # Verificar que el contacto existe y pertenece al usuario
        contacto = obtener_contacto(id, session['usuario_id'])
        if not contacto:
            flash('Contacto no encontrado.', 'danger')
            return redirect('/contactos')
        
        exitoso, mensaje = eliminar_contacto(id, session['usuario_id'])
        
        if exitoso:
            flash(mensaje, 'success')
        else:
            flash(mensaje, 'danger')
        
        return redirect('/contactos')

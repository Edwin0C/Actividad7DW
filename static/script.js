// Script general de la aplicación

document.addEventListener('DOMContentLoaded', function() {
  // Cerrar alertas automáticamente después de 5 segundos
  const alertas = document.querySelectorAll('.alert');
  alertas.forEach(alerta => {
    setTimeout(() => {
      const bsAlert = new bootstrap.Alert(alerta);
      bsAlert.close();
    }, 5000);
  });

  // Validación de formularios
  const formularios = document.querySelectorAll('form');
  formularios.forEach(form => {
    form.addEventListener('submit', function(e) {
      if (!form.checkValidity()) {
        e.preventDefault();
        e.stopPropagation();
      }
      form.classList.add('was-validated');
    });
  });
});

// Función para confirmar eliminación (puede ser reutilizada)
function confirmar(mensaje = '¿Estás seguro de que deseas continuar?') {
  return confirm(mensaje);
}

// Función para mostrar mensajes personalizados
function mostrarMensaje(tipo, mensaje) {
  const alertDiv = document.createElement('div');
  alertDiv.className = `alert alert-${tipo} alert-dismissible fade show`;
  alertDiv.innerHTML = `
    ${mensaje}
    <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
  `;
  
  const contenedor = document.querySelector('.container');
  contenedor.insertBefore(alertDiv, contenedor.firstChild);
  
  setTimeout(() => {
    const bsAlert = new bootstrap.Alert(alertDiv);
    bsAlert.close();
  }, 5000);
}

# TEMA 4 - PRÁCTICA 4: FORMULARIO WEB CON PARCHE PARA COLAB
from flask import Flask, request, render_template_string
# 👇 Esta es la herramienta mágica de Google Colab
from google.colab.output import serve_kernel_port_as_window

app = Flask(__name__)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Práctica 4 - Registro y Perfil</title>
    <style>
        body { font-family: 'Arial', sans-serif; background-color: #f4f7f6; padding: 40px; }
        .card { background: white; padding: 30px; border-radius: 10px; box-shadow: 0 4px 15px rgba(0,0,0,0.1); max-width: 450px; margin: auto; }
        h2 { color: #2c3e50; text-align: center; }
        label { font-weight: bold; display: block; margin-top: 15px; color: #34495e; }
        input[type="text"], input[type="email"] { width: 100%; padding: 10px; margin-top: 5px; border: 1px solid #ccc; border-radius: 5px; box-sizing: border-box; }
        input[type="submit"] { background-color: #27ae60; color: white; border: none; padding: 12px; width: 100%; border-radius: 5px; margin-top: 20px; cursor: pointer; font-size: 16px; }
        .profile-data { background-color: #e8f4f8; padding: 15px; border-left: 5px solid #2980b9; margin-top: 15px; border-radius: 4px; }
    </style>
</head>
<body>
    <div class="card">
        {% if perfil %}
            <h2>📋 Página de Perfil de Usuario</h2>
            <div class="profile-data">
                <p><strong>Nombre Completo:</strong> {{ perfil.nombre }}</p>
                <p><strong>Correo Electrónico:</strong> {{ perfil.correo }}</p>
                <p style="color: green; font-weight: bold; text-align: center;">¡Datos cargados con éxito!</p>
            </div>
            <p style="text-align: center;"><a href="/" style="color: #2980b9; text-decoration: none;">Registrar otro usuario</a></p>
        {% else %}
            <h2>📝 Formulario de Registro Personal</h2>
            <form method="POST">
                <label>Nombre Completo:</label>
                <input type="text" name="nombre" required>
                <label>Correo Electrónico:</label>
                <input type="email" name="correo" required>
                <input type="submit" value="Generar Página de Perfil">
            </form>
        {% endif %}
    </div>
</body>
</html>
"""

@app.route('/', methods=['GET', 'POST'])
def gestion_perfil():
    perfil = None
    if request.method == 'POST':
        perfil = {
            'nombre': request.form['nombre'],
            'correo': request.form['correo']
        }
    return render_template_string(HTML_TEMPLATE, perfil=perfil)

# 🌐 Abrimos la ventana del puerto ANTES de arrancar Flask
serve_kernel_port_as_window(5000)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)

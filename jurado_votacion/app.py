from flask import Flask, render_template, request, redirect, url_for, session, flash
from functools import wraps

app = Flask(__name__)
app.secret_key = 'puyana_votacion_secret_2024'

# Base de datos simulada de usuarios (jurados)
USUARIOS = {
    'jurado01': {'password': '1234', 'nombre': 'Carlos Gómez', 'mesa': 1},
    'jurado02': {'password': '1234', 'nombre': 'María López', 'mesa': 2},
    'jurado03': {'password': '1234', 'nombre': 'Andrés Torres', 'mesa': 3},
    'admin':    {'password': 'admin123', 'nombre': 'Administrador', 'mesa': None},
}

# Candidatos para votar
CANDIDATOS = [
    {'id': 1, 'nombre': 'Ana Sofía Ramírez', 'grado': '11A', 'propuesta': 'Más espacios verdes y actividades culturales'},
    {'id': 2, 'nombre': 'Juan David Pérez',  'grado': '11B', 'propuesta': 'Mejora de la biblioteca y laboratorios'},
    {'id': 3, 'nombre': 'Valeria Suárez',    'grado': '10A', 'propuesta': 'Deporte, salud y bienestar estudiantil'},
]

# Registro de votos por mesa
votos = {}  # {mesa: {candidato_id: count}}


def login_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if 'usuario' not in session:
            flash('Debes iniciar sesión primero.', 'warning')
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated


@app.route('/', methods=['GET', 'POST'])
def login():
    if 'usuario' in session:
        return redirect(url_for('dashboard'))

    error = None
    if request.method == 'POST':
        usuario = request.form.get('usuario', '').strip()
        password = request.form.get('password', '').strip()

        if usuario in USUARIOS and USUARIOS[usuario]['password'] == password:
            session['usuario'] = usuario
            session['nombre']  = USUARIOS[usuario]['nombre']
            session['mesa']    = USUARIOS[usuario]['mesa']
            return redirect(url_for('dashboard'))
        else:
            error = 'Usuario o contraseña incorrectos.'

    return render_template('login.html', error=error)


@app.route('/dashboard')
@login_required
def dashboard():
    mesa = session.get('mesa')
    votos_mesa = votos.get(mesa, {}) if mesa else {}
    total_votos = sum(votos_mesa.values())
    return render_template('dashboard.html',
                           candidatos=CANDIDATOS,
                           votos_mesa=votos_mesa,
                           total_votos=total_votos)


@app.route('/registrar_voto/<int:candidato_id>', methods=['POST'])
@login_required
def registrar_voto(candidato_id):
    mesa = session.get('mesa')
    if mesa is None:
        flash('El administrador no puede registrar votos.', 'danger')
        return redirect(url_for('dashboard'))

    if mesa not in votos:
        votos[mesa] = {}

    candidato_ids = [c['id'] for c in CANDIDATOS]
    if candidato_id not in candidato_ids:
        flash('Candidato inválido.', 'danger')
        return redirect(url_for('dashboard'))

    votos[mesa][candidato_id] = votos[mesa].get(candidato_id, 0) + 1
    nombre_candidato = next(c['nombre'] for c in CANDIDATOS if c['id'] == candidato_id)
    flash(f'Voto registrado para {nombre_candidato}.', 'success')
    return redirect(url_for('dashboard'))


@app.route('/resultados')
@login_required
def resultados():
    # Consolidar votos totales
    totales = {c['id']: 0 for c in CANDIDATOS}
    por_mesa = {}

    for mesa_id, votos_mesa in votos.items():
        por_mesa[mesa_id] = votos_mesa
        for cid, cnt in votos_mesa.items():
            totales[cid] = totales.get(cid, 0) + cnt

    gran_total = sum(totales.values())
    return render_template('resultados.html',
                           candidatos=CANDIDATOS,
                           totales=totales,
                           por_mesa=por_mesa,
                           gran_total=gran_total)


@app.route('/logout')
def logout():
    session.clear()
    flash('Sesión cerrada correctamente.', 'info')
    return redirect(url_for('login'))


if __name__ == '__main__':
    app.run(debug=True, port=5000)

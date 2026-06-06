from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, logout_user, login_required, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime

app = Flask(__name__)
app.config['SECRET_KEY'] = 'troque-por-uma-chave-secreta-forte'
app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql://postgres:minhasenha123@localhost:5432/crud_flask'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)
login_manager = LoginManager(app)

# Modelos para o banco de dados.
class Usuario(UserMixin, db.Model):
    __tablename__ = 'usuarios'
    id        = db.Column(db.Integer, primary_key=True)
    nome      = db.Column(db.String(100), nullable=False)
    matricula = db.Column(db.String(50),  unique=True, nullable=False)
    senha     = db.Column(db.String(255), nullable=False)
    tarefas   = db.relationship('Tarefa', backref='autor', lazy=True)

class Tarefa(db.Model):
    __tablename__ = 'tarefas'
    id          = db.Column(db.Integer, primary_key=True)
    texto       = db.Column(db.String(200), nullable=False)
    data        = db.Column(db.Date, nullable=True)
    usuario_id  = db.Column(db.Integer, db.ForeignKey('usuarios.id'), nullable=False)

with app.app_context():
    db.create_all()

# Login Manager
@login_manager.user_loader
def load_user(user_id):
    return Usuario.query.get(int(user_id))

# Rotas
@app.route('/', methods=['GET', 'POST'])
def index():
    erro = None

    if request.method == 'POST' and not current_user.is_authenticated:
        matricula = request.form.get('matricula')
        senha     = request.form.get('senha')
        usuario   = Usuario.query.filter_by(matricula=matricula).first()

        if usuario and check_password_hash(usuario.senha, senha):
            login_user(usuario)
            return redirect(url_for('index'))
        else:
            erro = 'Matrícula ou senha incorretos.'

    tarefas = Tarefa.query.join(Usuario).order_by(
        Tarefa.data.asc().nulls_last()
    ).all()
    return render_template('index.html', tarefas=tarefas, erro=erro)

@app.route('/adicionar', methods=['POST'])
@login_required
def adicionar():
    texto    = request.form.get('tarefa', '').strip()
    data_str = request.form.get('data', '').strip()

    if not texto:
        flash('O título da tarefa não pode estar vazio.', 'erro')
        return redirect(url_for('index'))

    if not data_str:
        flash('A data da tarefa não pode estar vazia.', 'erro')
        return redirect(url_for('index'))

    data = datetime.strptime(data_str, '%Y-%m-%d').date()
    nova = Tarefa(texto=texto, data=data, usuario_id=current_user.id)
    db.session.add(nova)
    db.session.commit()
    return redirect(url_for('index'))

@app.route('/editar/<int:id>', methods=['GET', 'POST'])
@login_required
def editar(id):
    tarefa = Tarefa.query.get_or_404(id)
    if tarefa.usuario_id != current_user.id:
        return redirect(url_for('index'))

    if request.method == 'POST':
        novo_texto = request.form.get('texto', '').strip()
        data_str   = request.form.get('data', '').strip()

        if not novo_texto:
            flash('O título da tarefa não pode estar vazio.', 'erro')
            return redirect(url_for('editar', id=id))

        if not data_str:
            flash('A data da tarefa não pode estar vazia.', 'erro')
            return redirect(url_for('editar', id=id))

        tarefa.texto = novo_texto
        tarefa.data  = datetime.strptime(data_str, '%Y-%m-%d').date()
        db.session.commit()
        return redirect(url_for('index'))

    return render_template('editar.html', tarefa=tarefa)

@app.route('/remover/<int:id>')
@login_required
def remover(id):
    tarefa = Tarefa.query.get_or_404(id)
    if tarefa.usuario_id == current_user.id:
        db.session.delete(tarefa)
        db.session.commit()
    return redirect(url_for('index'))

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('index'))

# Rota para cadastrar usuários (use uma vez para criar contas)
@app.route('/registrar', methods=['GET', 'POST'])
def registrar():
    if request.method == 'POST':
        nome      = request.form.get('nome')
        matricula = request.form.get('matricula')
        senha     = request.form.get('senha')

        if Usuario.query.filter_by(matricula=matricula).first():
            return render_template('registrar.html', erro='Matrícula já cadastrada.')

        novo = Usuario(
            nome=nome,
            matricula=matricula,
            senha=generate_password_hash(senha)
        )
        db.session.add(novo)
        db.session.commit()
        return redirect(url_for('index'))

    return render_template('registrar.html', erro=None)

if __name__ == '__main__':
    app.run(debug=True)
import sqlite3
from flask import Flask, jsonify, redirect, render_template, request, session
from werkzeug.security import check_password_hash, generate_password_hash

app = Flask(__name__)
app.secret_key = 'chave_secreta_super_segura'


def get_db_connection():
  conexao = sqlite3.connect('inventory.db')
  conexao.row_factory = sqlite3.Row
  return conexao


# Rota principal: carrega os produtos salvos no banco do usuário logado
@app.route('/')
def index():
  if 'user_id' not in session:
    return redirect('/login')

  conexao = get_db_connection()
  itens = conexao.execute(
      'SELECT * FROM items WHERE user_id = ?', (session['user_id'],)
  ).fetchall()
  conexao.close()

  return render_template('index.html', itens=itens)


# Rota de Login
@app.route('/login', methods=['GET', 'POST'])
def login():
  session.clear()
  if request.method == 'POST':
    username = request.form.get('username')
    password = request.form.get('password')

    if not username or not password:
      return render_template('login.html', erro='Preencha usuário e senha.')

    conexao = get_db_connection()
    user = conexao.execute(
        'SELECT * FROM users WHERE username = ?', (username,)
    ).fetchone()
    conexao.close()

    if user is None or not check_password_hash(user['hash'], password):
      return render_template('login.html', erro='Usuário ou senha inválidos.')

    session['user_id'] = user['id']
    return redirect('/')

  return render_template('login.html')


# Rota de Cadastro de Usuário
@app.route('/register', methods=['POST'])
def register():
  username = request.form.get('username')
  password = request.form.get('password')

  if not username or not password:
    return render_template('login.html', erro='Preencha usuário e senha.')

  senha_hash = generate_password_hash(password)
  conexao = get_db_connection()

  try:
    conexao.execute(
        'INSERT INTO users (username, hash) VALUES (?, ?)',
        (username, senha_hash),
    )
    conexao.commit()
  except sqlite3.IntegrityError:
    conexao.close()
    return render_template('login.html', erro='Esse nome de usuário já existe.')

  conexao.close()
  return render_template(
      'login.html', sucesso='Conta criada! Agora faça login.'
  )


# Rota para adicionar um produto no banco
@app.route('/add', methods=['POST'])
def add_item():
  if 'user_id' not in session:
    return redirect('/login')

  product = request.form.get('product')
  description = request.form.get('description')
  amount = float(request.form.get('amount') or 0)
  value = float(request.form.get('value') or 0)

  conexao = get_db_connection()
  conexao.execute(
      'INSERT INTO items (user_id, product, description, amount, value) VALUES'
      ' (?, ?, ?, ?, ?)',
      (session['user_id'], product, description, amount, value),
  )
  conexao.commit()
  conexao.close()

  return redirect('/')


# Rota para apagar produtos selecionados no banco
@app.route('/delete', methods=['POST'])
def delete_items():
  if 'user_id' not in session:
    return jsonify({'status': 'unauthorized'}), 401

  dados = request.get_json()
  ids = dados.get('ids', [])

  if ids:
    conexao = get_db_connection()
    for item_id in ids:
      conexao.execute(
          'DELETE FROM items WHERE id = ? AND user_id = ?',
          (item_id, session['user_id']),
      )
    conexao.commit()
    conexao.close()

  return jsonify({'status': 'ok'})


# Rota de Logout
@app.route('/logout')
def logout():
  session.clear()
  return redirect('/login')


if __name__ == '__main__':
  app.run(debug=True)

import sqlite3
from werkzeug.security import generate_password_hash

def criar_banco():
    conexao = sqlite3.connect('inventory.db')
    cursor = conexao.cursor()

    cursor.execute(""" 
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            hash TEXT NOT NULL
        )
    """)

        # Cria a segunda tabela: items vinculada ao usuario
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            product TEXT NOT NULL,
            description TEXT,
            amount REAL NOT NULL,
            value REAL NOT NULL,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    """)


    try:
        cursor.execute(
            'INSERT INTO users (username, hash) VALUES (?, ?)',
            ('admin', generate_password_hash('12345678')),
        )
    except sqlite3.IntegrityError:
        pass

    # O commit e o close também devem ficar fora do try/except
    conexao.commit()
    conexao.close()

# Esta linha precisa estar sem espaços à esquerda (fora da função)
if __name__ == '__main__':
    criar_banco()

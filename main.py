import sqlite3

#conexao com o banco de dados

conexao = sqlite3.connect('biblioteca.db')
cursor = conexao.cursor()

#criando os livros
 
cursor.execute("""
CREATE TABLE IF NOT EXISTS livos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    titulo TEXT NOT NULL,
    autor TEXT  NOT NULL,
    ano INTEGER,                         
    disponivel TEXT     
                      
    )           
    """)

















def cadastrar_livro(titulo, autor, ano):
    conn = sqlite3.connect('biblioteca.db')
    cursor = conn.cursor()

    cursor.execute('''
    INSERT INTO livros (titulo, autor, ano, disponivel)
    VALUES (?, ?, ?, ?)
    ''', (titulo, autor, ano, "Sim"))

    conn.commit()
    conn.close()
    print(f'Livro "{titulo}" cadastrado com sucesso.')
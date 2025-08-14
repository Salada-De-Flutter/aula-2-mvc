from database.db import Database
from views.livro_view import LivroViews

class LivroController:
    def __init__(self, db_config):
        self.db = Database(
            dbname=db_config["dbname"],
            user=db_config["user"],
            password=db_config["password"],
            host=db_config["host"],
            port=db_config["port"]
        )
        self.criar_tabela_se_nao_existir()
        self.view = LivroViews()

    def criar_tabela_se_nao_existir(self):
        conn = self.db.connect()
        if conn:
            cur = conn.cursor()
            cur.execute("""
                CREATE TABLE IF NOT EXISTS livros (
                    id SERIAL PRIMARY KEY,
                    titulo VARCHAR(100) NOT NULL,
                    autor VARCHAR(100) NOT NULL,
                    ano INTEGER,
                    isbm VARCHAR(20) NOT NULL
                )
            """)
            conn.commit()
            cur.close()
            conn.close()

    def adicionar_livro(self, titulo, autor, ano, isbm):
        conn = self.db.connect()
        if conn:
            cur = conn.cursor()
            cur.execute("""
                INSERT INTO livros (titulo, autor, ano, isbm)
                VALUES (%s, %s, %s, %s) ON CONFLICT (id) DO NOTHING
            """, (titulo, autor, ano, isbm)
            )
            conn.commit()
            cur.close()
            conn.close()
            print("Livro adicionado com sucesso!")
        else:
            print("Erro ao adicionar livro.")

    def listar_livros(self, livros):
        self.view.exibir_livros(livros)

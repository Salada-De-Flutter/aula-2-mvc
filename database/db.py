import psycopg2
from psycopg2 import sql

class Database:
    def __init__(self, dbname, user, password, host, port):
        self.dbname = dbname
        self.user = user
        self.password = password
        self.host = host
        self.port = port
       
    def criar_database_se_nao_existir(self):
        try:
            # conecta ao BD
            conn = psycopg2.connect(
                dbname=self.dbname,
              
            )
            
        except Exception as e:
            print(f"Erro ao criar o banco de dados: {e}")
    
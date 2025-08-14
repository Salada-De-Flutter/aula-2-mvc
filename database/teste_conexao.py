import psycopg2

try:
    conn = psycopg2.connect(
        dbname="mvc_3b",
        user="postgres",
        password="geleira@1",
        host="127.0.0.1",
        port="5432"
    )
    print("Conexão bem-sucedida!")
except psycopg2.Error as e:
    print(f"Erro ao conectar ao banco de dados: {e}")
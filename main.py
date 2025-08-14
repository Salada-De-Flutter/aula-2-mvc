from controllers.livro_controller import LivroController

def main():
    print("Iniciando main")
    db_config = {
        "dbname": "mvc_3b",
        "user": "postgres",
        "password": "wcc@2023",
        "host": "127.0.0.1",
        "port": 5432
    }

    livro_controller = LivroController(db_config)

    # Exemplo de uso do livro_controller
    livro_controller.adicionar_livro("Escada de Prata", "Autor do Livro", 2023, "1234567890123")

if __name__ == "__main__":
    main()

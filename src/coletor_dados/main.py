import time

def main():
    print("Iniciando coleta de dados... Pressione Ctrl+C para encerrar.")

    try:
        while True:
            time.sleep(1)

    except KeyboardInterrupt:
        print("\nColeta finalizada com sucesso. Encerrando aplicação...")

if __name__ == "__main__":
    main()
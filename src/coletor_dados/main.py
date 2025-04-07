from logger import configurar_logger
import logging
import time

def main():
    configurar_logger()
    logging.info("Iniciando coleta de dados... Pressione Ctrl+C para encerrar.")

    try:
        while True:
            time.sleep(1)

    except KeyboardInterrupt:
        print()
        logging.info("Coleta finalizada com sucesso. Encerrando aplicação...")

if __name__ == "__main__":
    main()
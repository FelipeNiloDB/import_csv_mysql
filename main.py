import os
import pandas as pd
import mysql.connector
from config import MYSQL_CONFIG, DATA_PATH
import logging

# Configuração de logs
logging.basicConfig(
    filename="import_csv.log",
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)

def conectar_mysql():
    try:
        return mysql.connector.connect(**MYSQL_CONFIG)
    except mysql.connector.Error as err:
        logging.error(f"Erro de conexão ao MySQL: {err}")
        raise

def importar_csv_para_mysql(caminho_csv, tabela_destino):
    try:
        df = pd.read_csv(caminho_csv)
        df.dropna(inplace=True)

        conn = conectar_mysql()
        cursor = conn.cursor()

        colunas = ", ".join([f"`{col}` TEXT" for col in df.columns])
        cursor.execute(f"CREATE TABLE IF NOT EXISTS {tabela_destino} ({colunas});")

        colunas_str = ", ".join([f"`{col}`" for col in df.columns])
        placeholders = ", ".join(["%s"] * len(df.columns))
        insert_query = f"INSERT INTO {tabela_destino} ({colunas_str}) VALUES ({placeholders})"

        for _, row in df.iterrows():
            cursor.execute(insert_query, tuple(row))

        conn.commit()
        cursor.close()
        conn.close()

        logging.info(f"Arquivo {caminho_csv} importado para {tabela_destino}.")
        print(f"[OK] {caminho_csv} → {tabela_destino}")
    except Exception as e:
        logging.error(f"Erro ao importar {caminho_csv}: {e}")
        print(f"[ERRO] {caminho_csv}: {e}")

def rotina_importacao():
    arquivos_csv = [f for f in os.listdir(DATA_PATH) if f.endswith(".csv")]
    if not arquivos_csv:
        logging.warning("Nenhum arquivo CSV encontrado para importar.")
        print("Nenhum arquivo CSV encontrado.")
        return

    for arquivo in arquivos_csv:
        caminho = os.path.join(DATA_PATH, arquivo)
        nome_tabela = os.path.splitext(arquivo)[0]
        importar_csv_para_mysql(caminho, nome_tabela)

if __name__ == "__main__":
    logging.info("Iniciando rotina de importação")
    rotina_importacao()
    logging.info("Rotina finalizada")

from airflow import DAG
from airflow.decorators import task
from datetime import datetime

with DAG(
    dag_id="etl_transacoes",
    start_date=datetime(2022, 1, 1),
    schedule="*/15 * * * *",
    catchup=False,
    tags=["etl", "production"]
) as dag:

    @task
    def extract_from_source(table):
        print(f"Lendo dados da tabela {table} no banco vendas_prod...")
        return f"/tmp/extract_{table}.json"

    @task
    def transform_data(file_path):
        print(f"Aplicando transformações no arquivo {file_path}")
        return file_path

    @task
    def load_to_lake(file_path, target_bucket):
        print(f"Enviando {file_path} para o bucket s3://{target_bucket}/")

    raw_file = extract_from_source("transacoes")
    transformed_file = transform_data(raw_file)
    load_to_lake(transformed_file, "data_lake_bronze_prod")
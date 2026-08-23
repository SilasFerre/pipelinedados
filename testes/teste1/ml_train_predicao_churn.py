from airflow import DAG
from airflow.decorators import task
from datetime import datetime

with DAG(
    dag_id="ml_train_predicao_churn",
    start_date=datetime(2022, 1, 1),
    schedule="@monthly",
    catchup=False,
    tags=["ml", "training"]
) as dag:

    @task
    def prepare_dataset(features):
        print(f"Preparando dados com as features: {features}")
        return "dataset_ready"

    @task
    def train_model(dataset_status, model_type, epochs):
        print(f"Treinando modelo {model_type} por {epochs} épocas...")
        return {"accuracy": 0.94, "status": "trained"}

    @task
    def evaluate_and_deploy(metrics, min_accuracy):
        acc = metrics.get("accuracy", 0)
        if acc >= min_accuracy:
            print(f"Acurácia de {acc} superou o limite de {min_accuracy}. Modelo publicado!")
        else:
            print(f"Acurácia de {acc} abaixo do limite. Treinamento descartado.")

    dataset = prepare_dataset(['idade_usuario', 'frequencia_log_in'])
    metrics = train_model(dataset, "Random_Forest", 100)
    evaluate_and_deploy(metrics, 0.85)
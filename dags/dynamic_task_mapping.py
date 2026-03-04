from airflow import DAG
from airflow.decorators import task
from datetime import datetime
import random

with DAG(dag_id="dynamic_task_mapping", start_date=datetime(2022, 1,1), schedule="@daily", catchup=False) as dag:

    @task
    def get_files():
        return ["file_{nb}" for nd in range(random.randint(3, 5))]


    @task
    def download_files(folder: str, file: str):
        print(f"{folder}/{file}")
    
    files = download_files.partial(folder="/usr/local").expand(file=get_files())
from airflow import DAG
from airflow.decorators import task
from datetime import datetime

def create_dag(filename):
    with DAG(f"process_DAG_ID_HOLDER", start_date=datetime(2022, 1, 1),
             schedule="SCHEDULE_INTERVAL_HOLDER", catchup=False) as dag:
        
        @task
        def extract(filename):
            return filename
        
        @task
        def process(filename):
            return filename
        
        @task
        def send_email(filename):
            print(filename)
            return filename
        
        send_email(process(extract("INPUT_HOLDER")))
    
    return dag

for file in ("fileA.csv", "fileB.csv", "fileC.csv"):
    globals()[f"dag_{file}"] = create_dag(file)
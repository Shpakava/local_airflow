from airflow.decorators import dag, task
from airflow.providers.amazon.aws.sensors.s3 import S3KeySensor
from datetime import datetime

@dag(
    schedule=None,
    start_date=datetime(2023, 1, 1),
    tags=['aws', 'minio'],
    catchup=False
)
def my_dag():

    wait_for_file = S3KeySensor(
        task_id="wait_for_file",
        aws_conn_id="minio_conn",
        bucket_key="s3://airflow-bucket/data_*",
        wildcard_match=True,
        timeout=600,
        poke_interval=10
    )

    @task
    def process_file():
        print("I processed the file!")

    wait_for_file >> process_file()

my_dag()
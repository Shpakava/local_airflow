from airflow.decorators import dag, task
from airflow.sensors.filesystem import FileSensor
from datetime import datetime
import os

@dag(
    schedule=None,
    start_date=datetime(2023, 1, 1),
    tags=['sensor', 'producer'],
    catchup=False
)
def second_dag():

    @task
    def create_files():
        base_path = '/usr/local/airflow/include'
        files = ['data_1.csv', 'data_2.csv', 'data_3.csv']
        for file_name in files:
            file_path = os.path.join(base_path, file_name)
            with open(file_path, 'w') as f:
                f.write('id,data\n1,test_content')
                print(f'File {file_name} created')

    create_files()

second_dag()
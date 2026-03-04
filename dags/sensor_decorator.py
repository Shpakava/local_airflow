from airflow.decorators import dag, task
from datetime import datetime
import requests

from airflow.sensors.base import PokeReturnValue


@dag(start_date=datetime(2023, 1, 1), schedule=None, catchup=False, tags=['learning_sensors'])
def shibe_sensor_dag():

    @task.sensor(poke_interval=10, timeout=300, mode="poke")
    def check_shibe_availability() -> PokeReturnValue:
        r = requests.get("http://google.com", timeout=10)

        if r.status_code == 200:
            return PokeReturnValue(is_done=True, xcom_value=r.json()[0])          
        else:
            print(f'API status: {r.status_code}')
            return PokeReturnValue(is_done=False, xcom_value=None)

    @task
    def print_shibe_picture_url(url):
        print(url)

    print_shibe_picture_url(check_shibe_availability())


shibe_sensor_dag()
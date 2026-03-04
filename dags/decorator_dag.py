from airflow.decorators import dag, task
from airflow.operators.python import get_current_context
from datetime import datetime

@dag(start_date=datetime(2022, 1, 1), schedule="@once")
def decorator_dag():

    @task(retries=3)
    def start(): # Либо указать прямо здесь ti=None и тд
        context = get_current_context() #Получение доступа к переменным контекста
        print(context)
        return "success"
    
    @task.branch
    def choose_task(next_task: str):
        return next_task
    
    @task(retries=1)
    def success():
        print("success")

    @task
    def failure():
        print("failure")
    
    choose_task(start()) >> [success(), failure()]

decorator_dag()
from airflow.sdk import dag, task, chain
from pendulum import datetime

@dag(
    schedule="@daily",
    start_date=datetime(2026, 2, 10),
    description="This dag does...",
    tags=["team_a", "source_a"],
    max_consecutive_failed_dag_runs=3
    )

def study_dag():

    @task
    def task_a():
        print("Hello from task A!")

    @task
    def task_b():
        print("Hello from task B!")

    @task
    def task_c():
        print("Hello from task C!")

    @task
    def task_d():
        print("Hello from task D!")
    
    @task
    def task_e():
        print("Hello from task E!")
    
    # Вызов функции
    chain(task_a(), [task_b(), task_d()], [task_c(), task_e()])

    # Второй вариант
    # a = task_a()
    # a >> task_b() >> task_c()
    # a >> task_d() >> task_e()


study_dag() # Вызов DAG в конце файла обязателен
from airflow.sdk import dag, task

@dag
def my_xcom_dag():

    @task
    def task_a():
        val = 42
        return val # This will be pushed to XCom automatically

    @task
    def task_b(val: int):        
        print(val)

    val = task_a()
    task_b(val)

my_xcom_dag()
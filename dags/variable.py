from airflow.sdk import dag, task, Variable

@dag
def variable():

    @task
    def print_my_var():
        print(Variable.get("api", deserialize_json=True))
    
    print_my_var()

variable()
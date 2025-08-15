from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.bash import BashOperator

# Example DAG — requires an Airflow environment to run.
default_args = {
    'owner': 'airflow',
    'retries': 1,
    'retry_delay': timedelta(minutes=10),
}

with DAG(
    dag_id='movie_recommender_daily',
    start_date=datetime(2025, 1, 1),
    schedule_interval='@daily',
    catchup=False,
    default_args=default_args,
) as dag:

    run_pipeline = BashOperator(
        task_id='run_pipeline',
        bash_command='python -m src.pipeline'
    )

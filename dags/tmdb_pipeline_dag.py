from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime

import sys
sys.path.append("/opt/airflow/scripts")

from extract_tmdb import extract_movies
from transform_tmdb import transform_movies
from load_tmdb import load_movies


default_args = {
    "owner": "airflow",
    "retries": 2
}


with DAG(
    dag_id="tmdb_movie_pipeline",
    start_date=datetime(2024,1,1),
    schedule_interval="@daily",
    catchup=False,
    default_args=default_args
) as dag:


    extract_task = PythonOperator(
        task_id="extract_movies",
        python_callable=extract_movies
    )


    transform_task = PythonOperator(
        task_id="transform_movies",
        python_callable=transform_movies
    )


    load_task = PythonOperator(
        task_id="load_movies",
        python_callable=load_movies
    )


    extract_task >> transform_task >> load_task

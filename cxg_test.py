from airflow import DAG
from airflow.providers.common.sql.operators.sql import SQLExecuteQueryOperator
from datetime import datetime

with DAG(
    dag_id="cxg_snowflake_test",
    start_date=datetime(2026, 4, 22),
    schedule=None,
    catchup=False,
    tags=["cxg", "test"],
) as dag:

    read_customers = SQLExecuteQueryOperator(
        task_id="read_customers",
        conn_id="snowflake_test",      # note: conn_id not snowflake_conn_id
        sql="SELECT * FROM DB_TEST.PUBLIC.CUSTOMERS;",
    )

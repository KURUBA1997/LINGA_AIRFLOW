import pendulum
from airflow.sdk import dag, task
from airflow.timetables.trigger import CronTriggerTimetable


@dag(
    schedule=CronTriggerTimetable("0 8 * * *", timezone="Asia/Kolkata"),
    start_date=pendulum.datetime(2026, 12, 7, tz="Asia/Kolkata"),
    catchup=False,
)
def daily_demo():
    @task
    def run_job():
        print("Hello from the daily Airflow DAG")

    run_job()


daily_demo()

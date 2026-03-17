import os
import pandas as pd
import psycopg2
from dotenv import load_dotenv
from datetime import datetime

load_dotenv()

POSTGRES_USER = os.getenv("POSTGRES_USER")
POSTGRES_PASSWORD = os.getenv("POSTGRES_PASSWORD")
POSTGRES_DB = os.getenv("POSTGRES_DB")


def load_movies():

    df = pd.read_csv("/opt/airflow/data/movies_clean.csv")

    conn = psycopg2.connect(
        host="postgres",
        database=POSTGRES_DB,
        user=POSTGRES_USER,
        password=POSTGRES_PASSWORD
    )

    cur = conn.cursor()

    for _, row in df.iterrows():

        cur.execute("""
            INSERT INTO movies
            (id, title, release_date, popularity, vote_average, collected_at, last_updated)
            VALUES (%s,%s,%s,%s,%s,%s,%s)
            ON CONFLICT (id) DO UPDATE SET
            title = EXCLUDED.title,
            popularity = EXCLUDED.popularity,
            vote_average = EXCLUDED.vote_average,
            last_updated = EXCLUDED.last_updated
            WHERE movies.popularity <> EXCLUDED.popularity
               OR movies.vote_average <> EXCLUDED.vote_average
        """,
        (
            row["id"],
            row["title"],
            row["release_date"],
            row["popularity"],
            row["vote_average"],
            row["collected_at"],
            datetime.utcnow()
        ))

    conn.commit()
    cur.close()
    conn.close()

    print("Incremental load finished")

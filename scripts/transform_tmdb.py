import pandas as pd

def transform_movies():

    df = pd.read_csv("/opt/airflow/data/movies_raw.csv")

    df["release_date"] = pd.to_datetime(df["release_date"], errors="coerce")

    df = df.drop_duplicates(subset=["id"])

    df["title"] = df["title"].str.strip()

    df.to_csv("/opt/airflow/data/movies_clean.csv", index=False)

    return "/opt/airflow/data/movies_clean.csv"


if __name__ == "__main__":
    transform_movies()

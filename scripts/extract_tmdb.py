import os
import requests
import pandas as pd
from dotenv import load_dotenv
from datetime import datetime

load_dotenv()

API_KEY = os.getenv("TMDB_API_KEY")

BASE_URL = "https://api.themoviedb.org/3/movie/popular"

def extract_movies(pages=3):

    all_movies = []

    for page in range(1, pages + 1):

        url = f"{BASE_URL}?api_key={API_KEY}&language=en-US&page={page}"

        response = requests.get(url)

        data = response.json()

        for movie in data["results"]:

            all_movies.append({
                "id": movie["id"],
                "title": movie["title"],
                "release_date": movie["release_date"],
                "popularity": movie["popularity"],
                "vote_average": movie["vote_average"],
                "collected_at": datetime.utcnow()
            })

    df = pd.DataFrame(all_movies)

    df.to_csv("/opt/airflow/data/movies_raw.csv", index=False)

    return "/opt/airflow/data/movies_raw.csv"


if __name__ == "__main__":
    extract_movies()

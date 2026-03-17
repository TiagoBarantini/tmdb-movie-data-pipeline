from scripts.extract_tmdb import extract_movies

def test_extract():

    path = extract_movies(pages=1)

    assert path is not None

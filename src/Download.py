
import requests

from config import ACCESS_TOKEN

url_prueba = "https://api.themoviedb.org/3/authentication"
url_popular_movies = "https://api.themoviedb.org/3/movie/popular?language=en-US&page=1"

headers = {
    "accept": "application/json",
    "Authorization": f"Bearer {ACCESS_TOKEN}"
}

response = requests.get(url_popular_movies, headers=headers)

movies = response.json()["results"]

for movie in movies:
    print(f"Título: {movie['title']}")
    print(f"Fecha de estreno: {movie['release_date']}")
    print(f"Idioma original: {movie['original_language']}")
    print(f"Popularidad: {movie['popularity']}")
    print(f"Promedio de votos: {movie['vote_average']}")
    print(f"Descripción: {movie['overview']}")
    print("-" * 100)



# This is a solving script for the Hackerrank problem "Best TV Show in a Genre"
# I Got this question when I applied for a Senior Incident Response Specialist role at a A**da.

import requests

def bestInGenre(genre: str) -> str:
    url = "https://jsonmock.hackerrank.com/api/tvseries"
    page = 1
    highest_rated_show = None
    highest_rating = -1

    while True:
        response = requests.get(f"{url}?page={page}")
        data = response.json()

        for show in data['data']:
            if genre.lower() in show['genre'].lower():
                if show['imdb_rating'] > highest_rating:
                    highest_rated_show = show['name']
                    highest_rating = show['imdb_rating']
                elif show['imdb_rating'] == highest_rating:
                    if show['name'] < highest_rated_show:
                        highest_rated_show = show['name']

        if page >= data['total_pages']:
            break

        page += 1

    return highest_rated_show

if __name__ == "__main__":
    print("Action:", bestInGenre("Action"))
    print("Drama:", bestInGenre("Drama"))
    print("Horror:", bestInGenre("Horror"))
    print("Sci-Fi:", bestInGenre("Sci-Fi"))
    print("Comedy:", bestInGenre("Comedy"))

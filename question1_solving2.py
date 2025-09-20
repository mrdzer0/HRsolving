# I Got this question when I applied for a Senior Incident Response Specialist role at a A**da.
# This is a solving script for the Hackerrank problem "Best TV Show in a Genre"
# python3 solving2.py  0.29s user 0.06s system 3% cpu 9.436 total

from concurrent.futures import ThreadPoolExecutor, as_completed
import requests

BASE = "https://jsonmock.hackerrank.com/api/tvseries"
_session = requests.Session()  
_session.headers.update({"User-Agent": "python-requests/keep-alive"})

def _get_json(url: str) -> dict:
    r = _session.get(url, timeout=10)
    r.raise_for_status()
    return r.json()

def bestInGenre(genre: str) -> str:
    want = genre.casefold()  
    
    first = _get_json(f"{BASE}?page=1")
    total_pages = int(first.get("total_pages", 0) or 0)

    best_name = ""
    best_rating = -1.0

    def process(payload: dict):
        nonlocal best_name, best_rating
        for show in payload.get("data", []):
            tokens = [t.strip().casefold() for t in (show.get("genre", "")).split(",")]
            if want not in tokens:
                continue
            name = show.get("name", "")
            try:
                rating = float(show.get("imdb_rating", 0) or 0)
            except (ValueError, TypeError):
                rating = 0.0
            if (rating > best_rating) or (rating == best_rating and (best_name == "" or name < best_name)):
                best_rating = rating
                best_name = name

    process(first)

    if total_pages > 1:
        urls = [f"{BASE}?page={p}" for p in range(2, total_pages + 1)]
        with ThreadPoolExecutor(max_workers=8) as ex:
            for fut in as_completed([ex.submit(_get_json, u) for u in urls]):
                process(fut.result())

    return best_name

if __name__ == "__main__":
    print("Action:", bestInGenre("Action"))
    print("Drama:", bestInGenre("Drama"))
    print("Horror:", bestInGenre("Horror"))
    print("Sci-Fi:", bestInGenre("Sci-Fi"))
    print("Comedy:", bestInGenre("Comedy"))

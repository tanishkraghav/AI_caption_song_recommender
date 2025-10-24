import requests
import random

DEEZER_SEARCH_URL = "https://api.deezer.com/search"

def suggest_songs(mood: str, limit: int = 3):
    """
    Suggest songs using Deezer free API based on mood keywords.
    Falls back to random generic tracks if no results.
    """
    mood_key = mood.split(",")[0].strip().lower()

    try:
        response = requests.get(DEEZER_SEARCH_URL, params={"q": mood_key, "limit": limit})
        if response.status_code == 200:
            data = response.json()
            songs = []
            for track in data.get("data", []):
                title = track.get("title")
                artist = track.get("artist", {}).get("name")
                link = track.get("link")  # Deezer track link
                if title and artist:
                    songs.append(f"{title} – {artist} 🎶 [Listen]({link})")
            if songs:
                return songs
    except Exception as e:
        print("Deezer API error:", e)

    # fallback suggestions
    fallback = [
        "Happy – Pharrell Williams",
        "Viva La Vida – Coldplay",
        "Perfect – Ed Sheeran",
        "Sunset Lover – Petit Biscuit",
        "On Top of the World – Imagine Dragons"
    ]
    return random.sample(fallback, min(limit, len(fallback)))

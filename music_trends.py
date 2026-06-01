import requests

API_KEY = "ccff5cc20f31867499d4c81f80339717"
BASE_URL = "https://ws.audioscrobbler.com/2.0/"

def get_tags(artist, track_name):
    response = requests.get(BASE_URL, params={
        "method":   "track.getTopTags",
        "artist":   artist,
        "track":    track_name,
        "api_key":  API_KEY,
        "format":   "json",
    })
    data = response.json()
    tags = data["toptags"]["tag"]
    return [tag["name"] for tag in tags]

response = requests.get(BASE_URL, params={
    "method":  "chart.getTopTracks",
    "api_key": API_KEY,
    "format":  "json",
    "limit":   30,
})

data = response.json()
tracks = data["tracks"]["track"]

for i, track in enumerate(tracks, start=1):
    print(f"{i}. {track['name']} - {track['artist']['name']} ({int(track['playcount']):,} plays - {int(track['listeners']):,} listeners)")

genre_counts = {}

for track in tracks:
    tags = get_tags(track["artist"]["name"], track["name"])
    for tag in tags[:3]:
        if tag in genre_counts:
            genre_counts[tag]["tracks"] += 1
            genre_counts[tag]["listeners"] += int(track["listeners"])
        else:
            genre_counts[tag] = {"tracks": 1, "listeners": int(track["listeners"])}

sorted_genres = sorted(genre_counts.items(), key=lambda x: x[1]["tracks"], reverse=True)

for i, (genre, count) in enumerate(sorted_genres[:4], start=1):
    print(f"{i}. {genre}: {count['tracks']} tracks - {count['listeners']:,} total listeners")
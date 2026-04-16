import requests

API_KEY = "ccff5cc20f31867499d4c81f80339717"
BASE_URL = "http://ws.audioscrobbler.com/2.0/"

response = requests.get(BASE_URL, params={
    "method": "chart.getTopTracks",
    "api_key": API_KEY,
    "format": "json",
    "limit": 20,
})
data = response.json()
tracks = data["tracks"]["track"]
for i,track in enumerate(tracks,start=1):
    print(f"{i} {track["name"]} - {track["artist"]["name"]} ({track["playcount"]} plays {track["listeners"]} listeners)")


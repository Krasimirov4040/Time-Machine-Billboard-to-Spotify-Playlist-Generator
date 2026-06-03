from bs4 import BeautifulSoup
import requests
import spotipy
import os
from spotipy.oauth2 import SpotifyOAuth

Client_ID=""
Client_Secret=""
#2020-08-15
date_request=input("Which year do you want to travel to? Format YYYY-MM-DD: ")


URL=f"https://appbrewery.github.io/bakeboard-hot-100/{date_request}"
response= requests.get(URL)

sp = spotipy.Spotify(
    auth_manager=SpotifyOAuth(
        client_id=os.getenv("SPOTIPY_CLIENT_ID"),
        client_secret=os.getenv("SPOTIPY_CLIENT_SECRET"),
        redirect_uri="http://example.com",
        scope="playlist-modify-private"
    )
)


soup=BeautifulSoup(response.text,"html.parser")
song_names = [tag.getText().strip() for tag in soup.select("h3.chart-entry__title")]
scope="playlist-modify-private"
sp=spotipy.Spotify(auth_manager=SpotifyOAuth(scope=scope))
user_id = sp.current_user()["id"]
print("✅ Successfully authenticated! Your Spotify User ID:", user_id)
#Your Spotify User ID: "21tmjbvmyphd4w6vhde5lhppy"

print(f"\nFound {len(song_names)} songs.")
if song_names:
    print("First 3 songs: ",song_names[:3])
else:
    print("No songs")
song_uris=[]
year=date_request.split("-")[0]
for song in song_names:
    result= sp.search(q=f"track:{song} year:{year}",type="track")
    try:
        uri=result["tracks"]["items"][0]["uri"]
        song_uris.append(uri)
        print(f"Found: {song}")
    except IndexError:
        print(f"{song} not found on Spotify")
playlist = sp.current_user_playlist_create(
    name=f"{date_request} Billboard 100",
    public=False,
    description=f"Top songs from {date_request} - made with Python!!!"
)
print(f"\n Created playlist: {playlist["name"]}")

sp.playlist_add_items(playlist_id=playlist["id"],items=song_uris)
print(f"\nAdded {len(song_uris)} songs to your playlist!")
print(f"Open it on Spotify: {playlist["external_urls"]['spotify']}")


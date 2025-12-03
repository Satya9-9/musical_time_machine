from pprint import pprint

from dotenv import load_dotenv
import os
from bs4 import BeautifulSoup
import requests
import spotipy
from spotipy.oauth2 import SpotifyOAuth

year = input("Which year Do you want to travel to? Type the date in this format YYYY: ")
print(year)

header = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36"
}

urlz = "https://digitaldreamdoor.com/pages/bg_hits/bg_hits_" + year + ".html"
response = requests.get(urlz)
web_page = response.text
Soup = BeautifulSoup(web_page, "html.parser")

songs = []
current_song = ""

for tag in Soup.find_all("td"):
    if "s2" in tag.get("class", []):
        print(tag.get_text(strip=True), "\n\n")
        current_song += tag.get_text(strip=True) + " - "
    elif "s3" in tag.get("class", []):
        current_song += tag.get_text(strip=True)
        songs.append(current_song)
        current_song = ""

pprint(songs)

load_dotenv()

client_id = os.getenv("CLIENT_ID")
client_secret = os.getenv("CLIENT_SECRET")
redirect_uri = os.getenv("REDIRECT_URI")

sp = spotipy.Spotify(
    auth_manager=SpotifyOAuth(
        client_id=client_id,
        client_secret=client_secret,
        redirect_uri="https://example.com",
        scope="user-library-read playlist-modify-public"
    )
)

current_user = sp.current_user()
user_id = current_user["id"]

# Create a new playlist for the user
playlist = sp.user_playlist_create(
    user=user_id,
    name=f"{year}Billboard 100",
    public=True,
    description="Playlist created using Python"
)

print("Playlist created successfully!")
print("Playlist URL:", playlist["external_urls"]["spotify"])

spotifyied = []
for song in songs:
    result = sp.search(q=song, type="track", limit=1)
    try:
        track = result["tracks"]["items"][0]
        print("Found:", track["name"])
        spotifyied.append(track["uri"])
    except IndexError:
        print("Song not found:", song)

spotifyied = spotifyied[:100]
sp.playlist_add_items(playlist["id"], spotifyied, position=None)

# import spotipy
# from spotipy.oauth2 import SpotifyClientCredentials
#
# sp = spotipy.Spotify(auth_manager=SpotifyClientCredentials(client_id=client_id,
#                                                            client_secret=client_secret))
#
# results = sp.current_user_saved_tracks()
# for idx, item in enumerate(results['items']):
#     track = item['track']
#     print(idx, track['artists'][0]['name'], " – ", track['name'])
# print(results)
#
# for idx, item in enumerate(results['items']):
#     track = item['track']
#     print(idx, track['artists'][0]['name'], " – ", track['name'])

"""
Spotify Album Finder
---------------------
Search for an artist and list all their albums using the Spotify Web API.

Setup:
1. Go to https://developer.spotify.com/dashboard and create an app.
2. Copy your Client ID and Client Secret.
3. Set them as environment variables (recommended) OR paste them directly below:

    export SPOTIFY_CLIENT_ID="your_client_id"
    export SPOTIFY_CLIENT_SECRET="your_client_secret"

4. Install dependency:
    pip install requests

5. Run:
    python album_finder.py "Taylor Swift"
"""

import os
import sys
import requests

CLIENT_ID = os.environ.get("SPOTIFY_CLIENT_ID", "PASTE_YOUR_CLIENT_ID_HERE")
CLIENT_SECRET = os.environ.get("SPOTIFY_CLIENT_SECRET", "PASTE_YOUR_CLIENT_SECRET_HERE")


def get_access_token(client_id: str, client_secret: str) -> str:
    """Get an access token using the Client Credentials flow."""
    response = requests.post(
        "https://accounts.spotify.com/api/token",
        data={"grant_type": "client_credentials"},
        auth=(client_id, client_secret),
    )
    response.raise_for_status()
    return response.json()["access_token"]


def search_artist(token: str, artist_name: str) -> dict | None:
    """Search for an artist and return the top match."""
    headers = {"Authorization": f"Bearer {token}"}
    params = {"q": artist_name, "type": "artist", "limit": 1}
    response = requests.get(
        "https://api.spotify.com/v1/search", headers=headers, params=params
    )
    response.raise_for_status()
    items = response.json()["artists"]["items"]
    return items[0] if items else None


def get_albums(token: str, artist_id: str) -> list[dict]:
    """Fetch all albums for a given artist ID."""
    headers = {"Authorization": f"Bearer {token}"}
    params = {"include_groups": "album", "limit": 50}
    response = requests.get(
        f"https://api.spotify.com/v1/artists/{artist_id}/albums",
        headers=headers,
        params=params,
    )
    response.raise_for_status()
    return response.json()["items"]


def main():
    if len(sys.argv) < 2:
        print('Usage: python album_finder.py "Artist Name"')
        sys.exit(1)

    artist_name = " ".join(sys.argv[1:])

    if "PASTE_YOUR" in CLIENT_ID or "PASTE_YOUR" in CLIENT_SECRET:
        print("⚠️  Set SPOTIFY_CLIENT_ID and SPOTIFY_CLIENT_SECRET first (see script header).")
        sys.exit(1)

    token = get_access_token(CLIENT_ID, CLIENT_SECRET)
    artist = search_artist(token, artist_name)

    if not artist:
        print(f"No artist found for '{artist_name}'.")
        return

    print(f"\n🎤 Artist: {artist['name']} ({artist['followers']['total']:,} followers)\n")

    albums = get_albums(token, artist["id"])
    seen_titles = set()

    for album in albums:
        title = album["name"]
        if title in seen_titles:
            continue
        seen_titles.add(title)
        release_year = album["release_date"][:4]
        print(f"  📀 {title} ({release_year})")

    print(f"\nTotal albums found: {len(seen_titles)}")


if __name__ == "__main__":
    main()

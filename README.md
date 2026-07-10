# 🎵 Spotify Album Finder

A simple command-line tool that searches for an artist on Spotify and lists all of their albums.

## Features
- Search any artist by name
- Lists all albums with release year
- Uses Spotify's official Web API (Client Credentials flow — no user login needed)

## Setup

1. Clone this repo
   ```bash
   git clone https://github.com/YOUR-USERNAME/album-finder.git
   cd album-finder
   ```

2. Install dependencies
   ```bash
   pip install -r requirements.txt
   ```

3. Get Spotify API credentials
   - Go to the [Spotify Developer Dashboard](https://developer.spotify.com/dashboard)
   - Create an app → copy your **Client ID** and **Client Secret**

4. Set your credentials as environment variables
   ```bash
   export SPOTIFY_CLIENT_ID="your_client_id"
   export SPOTIFY_CLIENT_SECRET="your_client_secret"
   ```

## Usage

```bash
python album_finder.py "Taylor Swift"
```

Example output:
```
🎤 Artist: Taylor Swift (100,000,000 followers)

  📀 THE TORTURED POETS DEPARTMENT (2024)
  📀 1989 (Taylor's Version) (2023)
  📀 Midnights (2022)

Total albums found: 3
```

## Tech Stack
- Python 3
- Spotify Web API
- `requests` library

## Possible Improvements
- Add a `--json` flag to export results
- Show album cover art links
- Add a simple GUI or web frontend

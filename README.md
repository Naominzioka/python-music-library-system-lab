# Python Music Library — Short Description

A tiny learning project demonstrating class attributes and class methods with a `Song` class.

What it does:
- Create songs with `Song(name, artist, genre)`.
- Tracks total songs (`Song.count`).
- Keeps unique `Song.genres` and `Song.artists` lists.
- Counts songs per genre (`Song.genre_count`) and per artist (`Song.artist_count`).

Quick start:
```bash
python main.py        # run the example
pipenv run pytest -q  # run tests (if using pipenv)
```

Files:
- `lib/song.py` — Song class implementation
- `main.py` — simple runner demonstrating behavior
- `lib/testing/song_test.py` — tests

That's it — a minimal lab to practice class-level state in Python.

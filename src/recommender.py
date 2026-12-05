import csv
from typing import List, Dict, Tuple, Optional
from dataclasses import dataclass, asdict


@dataclass
class Song:
    """
    Represents a song and its attributes.
    Required by tests/test_recommender.py
    """
    id: int
    title: str
    artist: str
    genre: str
    mood: str
    energy: float
    tempo_bpm: float
    valence: float
    danceability: float
    acousticness: float


@dataclass
class UserProfile:
    """
    Represents a user's taste preferences.
    Required by tests/test_recommender.py
    """
    favorite_genre: str
    favorite_mood: str
    target_energy: float
    likes_acoustic: bool = False


class Recommender:
    """
    OOP implementation of the recommendation logic.
    Required by tests/test_recommender.py
    """
    def __init__(self, songs: List[Song]):
        self.songs = songs

    def recommend(self, user: UserProfile, k: int = 5) -> List[Song]:
        """Score all Song objects and return the top k sorted highest to lowest."""
        user_dict = asdict(user)
        scored = []
        for song in self.songs:
            total_score, _ = score_song(user_dict, asdict(song))
            scored.append((song, total_score))

        ranked = sorted(scored, key=lambda item: item[1], reverse=True)
        return [item[0] for item in ranked[:k]]

    def explain_recommendation(self, user: UserProfile, song: Song) -> str:
        """Return a human-readable explanation for why a Song was scored as it was."""
        _, reasons = score_song(asdict(user), asdict(song))
        return "; ".join(reasons)


def load_songs(csv_path: str) -> List[Dict]:
    """
    Loads songs from a CSV file and converts numeric columns to int/float.
    Required by src/main.py
    """
    songs = []
    with open(csv_path, mode="r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            songs.append({
                "id": int(row["id"]),
                "title": row["title"].strip(),
                "artist": row["artist"].strip(),
                "genre": row["genre"].strip(),
                "mood": row["mood"].strip(),
                "energy": float(row["energy"]),
                "tempo_bpm": float(row["tempo_bpm"]),
                "valence": float(row["valence"]),
                "danceability": float(row["danceability"]),
                "acousticness": float(row["acousticness"]),
            })
    return songs


def score_song(user_prefs: Dict, song: Dict) -> Tuple[float, List[str]]:
    """
    Scores a single song against user preferences.
    Required by recommend_songs() and src/main.py
    Expected return format: (score, reasons)
    """
    score = 0.0
    reasons = []

    # 1. Genre match (+2.0 points)
    fav_genre = str(user_prefs.get("favorite_genre", "")).strip().lower()
    if fav_genre and str(song.get("genre", "")).strip().lower() == fav_genre:
        score += 2.0
        reasons.append(f"genre match: {song['genre']} (+2.00)")

    # 2. Mood match (+1.0 point)
    fav_mood = str(user_prefs.get("favorite_mood", "")).strip().lower()
    if fav_mood and str(song.get("mood", "")).strip().lower() == fav_mood:
        score += 1.0
        reasons.append(f"mood match: {song['mood']} (+1.00)")

    # 3. Energy proximity (up to +2.0 points)
    target_energy = float(user_prefs.get("target_energy", 0.5))
    song_energy = float(song.get("energy", 0.5))
    energy_diff = abs(song_energy - target_energy)
    energy_points = max(0.0, 2.0 * (1.0 - energy_diff))
    score += energy_points
    reasons.append(
        f"energy closeness: {song_energy:.2f} vs {target_energy:.2f} (+{energy_points:.2f})"
    )

    # 4. Acoustic preference bonus (+1.0 point when user likes acoustic and song is acoustic)
    if user_prefs.get("likes_acoustic") is True and float(song.get("acousticness", 0.0)) >= 0.6:
        score += 1.0
        reasons.append(f"acoustic match: {song['acousticness']:.2f} (+1.00)")

    return round(score, 2), reasons


def recommend_songs(user_prefs: Dict, songs: List[Dict], k: int = 5) -> List[Tuple[Dict, float, str]]:
    """
    Functional implementation of the recommendation logic.
    Required by src/main.py
    Expected return format: (song_dict, score, explanation)
    """
    scored_songs = []
    for song in songs:
        total_score, reasons = score_song(user_prefs, song)
        explanation = "; ".join(reasons)
        scored_songs.append((song, total_score, explanation))

    ranked = sorted(scored_songs, key=lambda item: item[1], reverse=True)
    return ranked[:k]
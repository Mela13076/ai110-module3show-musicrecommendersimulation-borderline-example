from __future__ import annotations
from typing import List, Dict, Tuple
from dataclasses import dataclass
import csv


@dataclass
class Song:
    """Represents a song and its attributes (required by tests)."""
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
    """Represents a user's taste preferences (required by tests)."""
    favorite_genre: str
    favorite_mood: str
    target_energy: float
    likes_acoustic: bool


class Recommender:
    """OOP recommender (required by tests)."""

    def __init__(self, songs: List[Song]):
        self.songs = songs

    def recommend(self, user: UserProfile, k: int = 5) -> List[Song]:
        scored: List[Tuple[Song, float]] = []
        for song in self.songs:
            score, _ = score_song(
                {
                    "favorite_genre": user.favorite_genre,
                    "favorite_mood": user.favorite_mood,
                    "target_energy": user.target_energy,
                    "likes_acoustic": user.likes_acoustic,
                },
                {
                    "genre": song.genre,
                    "mood": song.mood,
                    "energy": song.energy,
                    "tempo_bpm": song.tempo_bpm,
                    "valence": song.valence,
                    "danceability": song.danceability,
                    "acousticness": song.acousticness,
                    "title": song.title,
                    "artist": song.artist,
                },
            )
            scored.append((song, score))

        # Sort by score (simple)
        scored.sort(key=lambda x: x[1], reverse=True)
        return [s for s, _ in scored[:k]]

    def explain_recommendation(self, user: UserProfile, song: Song) -> str:
        # Borderline: explanation exists, but it's fairly generic.
        score, reasons = score_song(
            {
                "favorite_genre": user.favorite_genre,
                "favorite_mood": user.favorite_mood,
                "target_energy": user.target_energy,
                "likes_acoustic": user.likes_acoustic,
            },
            {
                "genre": song.genre,
                "mood": song.mood,
                "energy": song.energy,
                "tempo_bpm": song.tempo_bpm,
                "valence": song.valence,
                "danceability": song.danceability,
                "acousticness": song.acousticness,
                "title": song.title,
                "artist": song.artist,
            },
        )

        # Keep reasons short + not fully tied to scoring math
        if not reasons:
            return f'"{song.title}" was recommended because it matches your preferences.'
        return f'"{song.title}" was recommended because: ' + ", ".join(reasons)


def load_songs(csv_path: str) -> List[Dict]:
    """Load songs from a CSV into a list of dictionaries (required by main.py)."""
    songs: List[Dict] = []
    with open(csv_path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            songs.append(
                {
                    "id": int(row["id"]),
                    "title": row["title"],
                    "artist": row["artist"],
                    "genre": row["genre"],
                    "mood": row["mood"],
                    "energy": float(row["energy"]),
                    "tempo_bpm": float(row["tempo_bpm"]),
                    "valence": float(row["valence"]),
                    "danceability": float(row["danceability"]),
                    "acousticness": float(row["acousticness"]),
                }
            )
    return songs


def score_song(user_prefs: Dict, song: Dict) -> Tuple[float, List[str]]:
    """
    Borderline scoring:
    - Uses a subset of attributes (genre + energy).
    - Mostly functional, but simplistic.
    Returns (score, reasons).
    """
    score = 0.0
    reasons: List[str] = []

    # Hardcoded genre bonus (simple)
    if song.get("genre") == user_prefs.get("favorite_genre"):
        score += 2.0
        reasons.append("genre match")

    # Energy closeness (basic numeric comparison)
    try:
        target = float(user_prefs.get("target_energy", 0.5))
        energy = float(song.get("energy", 0.0))
        score += max(0.0, 1.0 - abs(energy - target))
        reasons.append("energy is close")
    except Exception:
        # Borderline: ignore numeric errors instead of handling deeply
        reasons.append("energy check skipped")

    # Borderline: mood / tempo / valence etc. are present in the dataset
    # but not really used in scoring (subset logic).
    return score, reasons


def recommend_songs(user_prefs: Dict, songs: List[Dict], k: int = 5) -> List[Tuple[Dict, float, str]]:
    """
    Borderline recommender:
    - Produces recommendations, generally sorted.
    - Explanations are generic.
    Returns list of (song, score, explanation).
    """
    scored: List[Tuple[Dict, float, str]] = []

    for song in songs:
        score, reasons = score_song(user_prefs, song)
        explanation = "Matches your preferences" if not reasons else ", ".join(reasons)
        scored.append((song, score, explanation))

    scored.sort(key=lambda x: x[1], reverse=True)
    return scored[:2]
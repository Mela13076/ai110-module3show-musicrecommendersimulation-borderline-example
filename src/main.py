"""
Command line runner for the Music Recommender Simulation.

This file helps you quickly run and test your recommender.

You will implement the functions in recommender.py:
- load_songs
- score_song
- recommend_songs
"""

from recommender import load_songs, recommend_songs


def main() -> None:
    songs = load_songs("data/songs.csv")

    # Example user profiles to test with
    profiles = [
        {"name": "Pop Fan",      "favorite_genre": "pop",       "favorite_mood": "happy",    "target_energy": 0.8,  "likes_acoustic": False},
        {"name": "Chill Vibes",  "favorite_genre": "indie",     "favorite_mood": "chill",    "target_energy": 0.4,  "likes_acoustic": True},
        {"name": "Dance Energy", "favorite_genre": "electronic","favorite_mood": "energetic", "target_energy": 0.9,  "likes_acoustic": False},
    ]

    for profile in profiles:
        name = profile.pop("name")
        print(f"\n=== Recommendations for: {name} ===")
        recommendations = recommend_songs(profile, songs, k=5)
        for rec in recommendations:
            song, score, explanation = rec
            print(f"{song['title']} - Score: {score:.2f}")
            print(f"Because: {explanation}")
            print()


if __name__ == "__main__":
    main()

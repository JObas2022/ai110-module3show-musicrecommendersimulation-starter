from recommender import load_songs, recommend_songs


def print_recommendations(profile_name: str, prefs: dict, recs: list) -> None:
    print(f"\n=== Recommendations for: {profile_name} ===")
    print(f"Preferences: {prefs}")
    print("-" * 60)
    for rank, (song, score, explanation) in enumerate(recs, start=1):
        print(f"{rank}. {song['title']} - {song['artist']} | Score: {score:.2f}")
        print(f"   Reasons: {explanation}")


def main() -> None:
    songs = load_songs("data/songs.csv")
    print(f"Loaded songs: {len(songs)}")

    profiles = {
        "Default Pop/Happy": {
            "favorite_genre": "pop",
            "favorite_mood": "happy",
            "target_energy": 0.80,
            "likes_acoustic": False,
        },
        "Chill Lo-Fi Study": {
            "favorite_genre": "lofi",
            "favorite_mood": "chill",
            "target_energy": 0.35,
            "likes_acoustic": True,
        },
        "High-Energy Rock": {
            "favorite_genre": "rock",
            "favorite_mood": "intense",
            "target_energy": 0.92,
            "likes_acoustic": False,
        },
        "Edge Case (Conflicting Sad + High Energy)": {
            "favorite_genre": "pop",
            "favorite_mood": "sad",
            "target_energy": 0.90,
            "likes_acoustic": False,
        },
    }

    for name, prefs in profiles.items():
        top_recs = recommend_songs(prefs, songs, k=3)
        print_recommendations(name, prefs, top_recs)


if __name__ == "__main__":
    main()
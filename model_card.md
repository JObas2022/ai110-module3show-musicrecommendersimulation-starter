# 🎧 Model Card: Music Recommender Simulation

## 1. Model Name  

**MusicMaster 1.0**

---

## 2. Intended Use  

MusicMaster 1.0 is an educational, content-based music recommendation simulator built to demonstrate how song metadata and listener preference profiles are turned into ranked recommendations. It is designed for classroom exploration and testing transparent scoring rules rather than production streaming services or real-world commercial deployment. The model assumes listeners can clearly specify their preferred genre, mood, target energy level, and whether they like acoustic tracks up front.

---

## 3. How the Model Works  

MusicMaster 1.0 evaluates every song in the catalog against a listener's taste profile and adds up points across four simple rules:

- **Genre Match:** Awards 2 points when a song belongs to the listener's favorite genre.
- **Mood Match:** Awards 1 point when a song's mood tag matches what the listener wants to hear.
- **Energy Closeness:** Awards up to 2 points depending on how close the song's energy level is to the listener's target energy—tracks right on target earn the full 2 points, while tracks that are much calmer or louder earn fewer points.
- **Acoustic Preference:** Awards 1 extra point if the listener enjoys acoustic music and the song has a high acoustic score.

Compared to the starter template, I implemented the CSV data loader with numeric conversions, built the four-rule weighted scoring system with plain-English explanation strings, and expanded the catalog from 10 to 18 tracks[cite: 1, 4, 8].

---

## 4. Data  

The model reads from `data/songs.csv`, which was expanded from the original 10 starter tracks to **18 songs**. Each track includes `id`, `title`, `artist`, `genre`, `mood`, `energy`, `tempo_bpm`, `valence`, `danceability`, and `acousticness`. The catalog covers nine genres (`pop`, `lofi`, `rock`, `ambient`, `jazz`, `synthwave`, `indie pop`, `r&b`, and `hip-hop`) and seven moods (`happy`, `chill`, `intense`, `relaxed`, `moody`, `focused`, and `energetic`). Because the dataset is small and synthetic, many real-world styles (such as classical, Latin, metal, and country) and nuanced emotional tones (such as `sad` or `nostalgic`) are absent[cite: 1, 4, 8].

---

## 5. Strengths  

- **Strong Alignment for Well-Represented Profiles:** For listeners seeking `pop`, `lofi`, or `rock` with matching moods and energy targets, the top recommendations closely match musical intuition (for example, ranking *Library Rain* and *Midnight Coding* at the top for a calm, acoustic study profile).
- **Clear Explanations:** Every recommendation displays its exact point breakdown (`genre match`, `mood match`, `energy closeness`, `acoustic match`), making it easy to verify why one track ranked above another.
- **Balanced Energy Matching:** Measuring distance from `target_energy` works well for both low-energy (`0.35`) and high-energy (`0.92`) profiles rather than always favoring the loudest songs[cite: 1, 2, 4, 8].

---

## 6. Limitations and Bias 

- **Unused Audio Features:** Although `tempo_bpm`, `valence`, and `danceability` are included in `songs.csv`, the current scoring formula ignores them, missing key differences between bright upbeat tracks and darker moody tracks at similar energy levels.
- **Genre Imbalance & Filter Bubbles:** Genres like `pop` and `lofi` have 3 tracks each while `r&b` and `hip-hop` have only 1 track each, causing listeners with niche preferences to repeatedly see the same song at #1 followed by unrelated genres.
- **Rigid Genre Matching:** Exact string matching treats `pop` and `indie pop` as completely unrelated (`0` genre points), even when two songs have nearly identical tempo, energy, and mood.
- **Overfitting to Discrete Bonuses:** Because `genre` (`+2.0`) and `acousticness` (`+1.0`) act as fixed step bonuses, a track with the wrong mood can outrank a better emotional fit if it matches those exact tags[cite: 3, 4, 8].

---

## 7. Evaluation  

I verified MusicMaster 1.0 using automated unit tests (`py -m pytest`) and four distinct listener profiles: *Default Pop/Happy*, *Chill Lo-Fi Study*, *High-Energy Rock*, and a conflicting *Edge Case* combining `mood="sad"` with `target_energy=0.90`. I checked whether the top-3 rankings
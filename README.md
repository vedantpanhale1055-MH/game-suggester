# Game Suggester

A CLI tool that suggests a random mobile game from the Google Play Store based on a genre you pick.

## Features
- Choose from 5 genres: Arcade, Shooting, Car Race, Simulations, Open World
- Fetches live results from the Play Store using `google-play-scraper`
- Randomly recommends one game with its name, developer, and store link

## How to Run
```bash
pip install google-play-scraper
python game_suggest.py
```

## Example
Welcome to the Game Suggestion Program!
Please choose a genre from the following options:

arcade
shooting
car race
simulations
open world
Enter your choice (1-5): 1

💡 Suggested Game for Arcade Games
Name: Subway Surfers
Developer: SYBO Games
Link: https://play.google.com/store/apps/details?id=com.kiloo.subwaysurf

## Tech
- Python 3
- [`google-play-scraper`](https://pypi.org/project/google-play-scraper/)
- Built-in `random` module

## Possible Improvements
- Cache results to avoid repeated network calls
- Let user pick number of suggestions
- Handle network/API errors gracefully

requirements.txt (worth adding since this one has a dependency):
google-play-scraper
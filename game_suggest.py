
from google_play_scraper import search
import random

def suggest_game():
    print("Welcome to the Game Suggestion Program!")
    print("Please choose a genre from the following options:")
    print("1. arcade")
    print("2. shooting")
    print("3. car race")
    print("4. simulations")
    print("5. open world")

    choice = input("Enter your choice (1-5): ")

    
    keywords = {
        "1": "arcade games",
        "2": "shooting games",
        "3": "car racing games",
        "4": "simulation games",
        "5": "open world games"
    }

    if choice not in keywords:
        print("❌ Invalid choice. Try again.")
        return

    # Search games from Play Store (removed country)
    results = search(
        keywords[choice],
        n=10,   # number of results to fetch
        lang="en"
    )

    # Pick a random game from results
    game = random.choice(results)

    print("\n💡 Suggested Game for " + keywords[choice].title())
    print("Name: " + game['title'])
    print("Developer: " + game['developer'])
    print("Link: " + game['url'])

if __name__ == "__main__":
    suggest_game()

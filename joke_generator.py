import requests
import random

class JokeGenerator:
    """
    A simple random joke generator using JokeAPI
    No authentication required, completely free to use
    """
    
    BASE_URL = "https://v2.jokeapi.dev/joke"
    CATEGORIES = ["Any", "Misc", "Programming", "Knock-knock"]
    
    @staticmethod
    def get_random_joke():
        """Fetch a completely random joke"""
        try:
            response = requests.get(f"{JokeGenerator.BASE_URL}/Any")
            response.raise_for_status()
            return JokeGenerator._format_joke(response.json())
        except requests.exceptions.RequestException as e:
            return f"❌ Error fetching joke: {e}"
    
    @staticmethod
    def get_joke_by_category(category):
        """Fetch a joke from a specific category"""
        if category not in JokeGenerator.CATEGORIES:
            return f"❌ Invalid category. Use: {', '.join(JokeGenerator.CATEGORIES)}"
        
        try:
            response = requests.get(f"{JokeGenerator.BASE_URL}/{category}")
            response.raise_for_status()
            return JokeGenerator._format_joke(response.json())
        except requests.exceptions.RequestException as e:
            return f"❌ Error fetching joke: {e}"
    
    @staticmethod
    def get_multiple_jokes(count=5):
        """Fetch multiple random jokes"""
        jokes = []
        for _ in range(count):
            try:
                response = requests.get(f"{JokeGenerator.BASE_URL}/Any")
                response.raise_for_status()
                joke = JokeGenerator._format_joke(response.json())
                jokes.append(joke)
            except requests.exceptions.RequestException as e:
                jokes.append(f"❌ Error: {e}")
        return jokes
    
    @staticmethod
    def _format_joke(joke_data):
        """Format the API response into a readable joke"""
        if joke_data.get('error'):
            return "❌ Could not fetch joke"
        
        if joke_data.get('type') == 'twopart':
            return f"Q: {joke_data.get('setup')}\nA: {joke_data.get('delivery')}"
        else:
            return joke_data.get('joke')


# Example usage
if __name__ == "__main__":
    print("🎭 RANDOM JOKE GENERATOR\n")
    print("=" * 50)
    
    # Get a random joke
    print("\n📌 Random Joke:")
    print(JokeGenerator.get_random_joke())
    
    # Get a programming joke
    print("\n📌 Programming Joke:")
    print(JokeGenerator.get_joke_by_category("Programming"))
    
    # Get a knock-knock joke
    print("\n📌 Knock-Knock Joke:")
    print(JokeGenerator.get_joke_by_category("Knock-knock"))
    
    # Get multiple jokes
    print("\n📌 5 Random Jokes:")
    for i, joke in enumerate(JokeGenerator.get_multiple_jokes(5), 1):
        print(f"\n{i}. {joke}")
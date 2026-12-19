import requests

API_URL = "https://jsonplaceholder.typicode.com/posts/1"


def fetch_data():
    """Fetch one post from the public API and return it as a dictionary."""
    try:
        # Without a timeout, requests could wait forever if the network is down
        response = requests.get(API_URL, timeout=10)
    except requests.RequestException:
        return {}

    if response.status_code == 200:
        return response.json()
    return {}


if __name__ == "__main__":
    post = fetch_data()
    print("Fetched Post Title:", post.get("title", "No title found"))

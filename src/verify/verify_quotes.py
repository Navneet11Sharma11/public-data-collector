import requests
from bs4 import BeautifulSoup
import json
import os

def fetch_quotes_from_url(url):
    response = requests.get(url)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, 'html.parser')

    # Extract quotes, authors, and tags
    quotes = []
    for quote_div in soup.find_all('div', class_='quote'):
        text = quote_div.find('span', class_='text').get_text(strip=True)
        author = quote_div.find('small', class_='author').get_text(strip=True)
        tags = [tag.get_text(strip=True) for tag in quote_div.find_all('a', class_='tag')]
        quotes.append({'text': text, 'author': author, 'tags': tags})
    return quotes

def verify_data(file_path, url):
    # Load data from JSON file
    with open(file_path, 'r', encoding='utf-8') as file:
        file_data = json.load(file)

    # Fetch data from the URL
    url_data = fetch_quotes_from_url(url)

    # Compare the two datasets
    if file_data == url_data:
        print("The data in the file matches the data on the website.")
    else:
        print("The data in the file does NOT match the data on the website.")
        print("\nDifferences:")
        print(f"File data: {file_data}")
        print(f"URL data: {url_data}")

if __name__ == "__main__":
    # Update the file path to point to the 'data' folder
    file_path = os.path.join("data", "quotes_data.json")  # Path to your JSON file
    url = "http://quotes.toscrape.com/"
    verify_data(file_path, url)
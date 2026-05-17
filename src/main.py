import os
from collectors.web_scraper import WebScraper
from utils.helpers import save_to_file

def main():
    print("Starting the public data collection process...")

    scraper = WebScraper()
    os.makedirs("data", exist_ok=True)

    websites = {
        "quotes": "http://quotes.toscrape.com/",
        "books": "http://books.toscrape.com/",
        "open_data": "https://data.gov/",
        "tech_news": "https://techcrunch.com/",
        "python_docs": "https://docs.python.org/3/"
    }

    for name, url in websites.items():
        print(f"Fetching data from {name}: {url}")
        raw_data = scraper.fetch_data(url)
        processed_data = scraper.parse_data(raw_data, source=name)

        file_path = os.path.join("data", f"{name}_data.json")
        save_to_file(processed_data, file_path)
        print(f"Data from {name} saved to {file_path}")

    print("Data collection completed.")

if __name__ == "__main__":
    main()
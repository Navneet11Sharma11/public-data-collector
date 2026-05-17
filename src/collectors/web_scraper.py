import requests
from bs4 import BeautifulSoup

class WebScraper:
    def fetch_data(self, url):
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            return response.text
        except requests.RequestException as exc:
            print(f"Error fetching {url}: {exc}")
            return None

    def parse_data(self, raw_html, source=None):
        if not raw_html:
            return []

        soup = BeautifulSoup(raw_html, "html.parser")
        if source == "quotes":
            return self._parse_quotes(soup)
        if source == "books":
            return self._parse_books(soup)
        if source == "python_docs":
            return self._parse_python_docs(soup)
        return self._parse_generic(soup, source)

    def _parse_quotes(self, soup):
        quotes = []
        for quote_block in soup.select("div.quote"):
            text = quote_block.select_one("span.text")
            author = quote_block.select_one("small.author")
            tags = [tag.get_text(strip=True) for tag in quote_block.select("div.tags a.tag")]
            if text and author:
                quotes.append({
                    "text": text.get_text(strip=True),
                    "author": author.get_text(strip=True),
                    "tags": tags
                })
        return quotes

    def _parse_books(self, soup):
        books = []
        for book in soup.select("article.product_pod"):
            title_el = book.select_one("h3 a")
            price_el = book.select_one("p.price_color")
            availability_el = book.select_one("p.instock.availability")
            if title_el and price_el:
                books.append({
                    "title": title_el["title"].strip(),
                    "price": price_el.get_text(strip=True),
                    "availability": availability_el.get_text(strip=True) if availability_el else ""
                })
        return books

    def _parse_python_docs(self, soup):
        docs = []
        for section in soup.select("div.toctree-wrapper li a")[:20]:
            docs.append({
                "title": section.get_text(strip=True),
                "link": section.get("href")
            })
        return [{"source": "python_docs", "sections": docs}] if docs else []

    def _parse_generic(self, soup, source):
        title = soup.title.string.strip() if soup.title else ""
        links = []
        for a in soup.select("a[href]")[:20]:
            links.append({
                "text": a.get_text(strip=True),
                "href": a.get("href")
            })
        return [{"source": source, "title": title, "links": links}]
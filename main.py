import json
import re
import time
import requests
from bs4 import BeautifulSoup
from pydantic import BaseModel, Field, ValidationError

BASE_URL = "http://books.toscrape.com/"
HEADERS = {
    "User-Agent": "MyPoliteScraper/1.0 (Academic Project; polite-student-bot)"
}
DELAY_SECONDS = 1.0

class BookSchema(BaseModel):
    title: str = Field(..., min_length=1)
    price: float = Field(..., ge=0.0)
    in_stock: bool
    rating: str

def clean_price(price_str: str) -> float:
    match = re.search(r"[\d.]+", price_str)
    if match:
        return float(match.group())
    raise ValueError(f"Geçersiz fiyat formatı: {price_str}")

def parse_rating(classes: list) -> str:
    ratings = ["One", "Two", "Three", "Four", "Five"]
    for cls in classes:
        if cls in ratings:
            return cls
    return "Unknown"

def fetch_page(url: str) -> str | None:
    try:
        print(f"[İSTEK] {url} çekiliyor...")
        response = requests.get(url, headers=HEADERS, timeout=10)
        response.raise_for_status()
        time.sleep(DELAY_SECONDS)
        return response.text
    except requests.RequestException as e:
        print(f"[HATA] {url} alınırken sorun oluştu: {e}")
        return None

def scrape_books():
    valid_books = []
    for page in range(1, 4):
        if page == 1:
            url = BASE_URL + "index.html"
        else:
            url = BASE_URL + f"catalogue/page-{page}.html"
            
        html = fetch_page(url)
        if not html:
            continue
            
        soup = BeautifulSoup(html, "html.parser")
        articles = soup.find_all("article", class_="product_pod")
        
        for article in articles:
            try:
                title = article.h3.a["title"]
                price_raw = article.find("p", class_="price_color").text
                stock_raw = article.find("p", class_="instock availability").text.strip()
                rating_classes = article.find("p", class_="star-rating")["class"]
                
                price = clean_price(price_raw)
                in_stock = "In stock" in stock_raw
                rating = parse_rating(rating_classes)
                
                book_data = BookSchema(
                    title=title,
                    price=price,
                    in_stock=in_stock,
                    rating=rating
                )
                
                valid_books.append(book_data.model_dump())
                
            except (AttributeError, KeyError, ValueError, ValidationError) as e:
                print(f"[SKIPPED] Hatalı/Eksik kayıt atlandı: {e}")
                continue

    output_filename = "books.json"
    with open(output_filename, "w", encoding="utf-8") as f:
        json.dump(valid_books, f, ensure_ascii=False, indent=4)
        
    print(f"\n[TAMAMLANDI] Toplam {len(valid_books)} veri başarıyla '{output_filename}' dosyasına yazıldı.")

if __name__ == "__main__":
    scrape_books()

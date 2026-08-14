# Polite Web Scraper with Pydantic Validation

A Python web scraper that extracts structured data while following ethical scraping practices, implementing request rate limiting, Custom User-Agent headers, Regex text cleaning, and strict data validation using Pydantic.

## 🚀 Key Features
* **Ethical Scraping (Polite Bot):** Custom `User-Agent` header identification and automated request throttling (`1.0s delay`) to prevent target server overload.
* **Strict Data Validation:** Utilizes `Pydantic` schemas (`BookSchema`) to validate data types, non-empty titles, and price bounds before storage.
* **Regex Data Extraction:** Uses regular expressions to clean raw price strings into floating-point numbers.
* **Structured Output:** Automatically exports validated results into a formatted `books.json` file.

## 🛠️ Tech Stack
* **Language:** Python 3.x
* **Parsing & Scraping:** `requests`, `beautifulsoup4`
* **Validation & Types:** `pydantic`
* **Data Processing:** `re` (Regex), `json`

## 📌 Output Sample
```json
[
    {
        "title": "A Light in the Attic",
        "price": 51.77,
        "in_stock": true,
        "rating": "Three"
    }
]
```

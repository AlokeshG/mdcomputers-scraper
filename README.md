# MDComputers Product Scraper

A Python-based web scraper that extracts product information from the MDComputers website based on a user-provided search term. The scraped data is exported into a CSV file for easy analysis.

## Features

- Search products by keyword
- Extract product details including:
  - Product Name
  - Price
  - Product URL
  - Product Image URL
- Export results to CSV
- Uses Selenium and BeautifulSoup for scraping

## Tech Stack

- Python 3.x
- Selenium
- BeautifulSoup4
- Pandas
- WebDriver Manager

## Installation

Clone the repository:

```bash
git clone https://github.com/<your-username>/mdcomputers-product-scraper.git
cd mdcomputers-product-scraper
```

Install the required packages:

```bash
pip install -r requirements.txt
```

## Usage

Run the scraper using:

```bash
python scraper.py --search "external harddrive"
```

Example:

```bash
python scraper.py --search "gaming mouse"
```

## Output

The scraper creates a CSV file containing:

| Name | Price | Product URL | Image |
|------|------|-------------|-------|

Example output file:

```
external_harddrive.csv
```

## Project Structure

```
mdcomputers-product-scraper/
│
├── scraper.py
├── requirements.txt
├── README.md
└── output.csv
```

## Notes

- Selenium is used because the MDComputers website may restrict direct HTTP requests (HTTP 403), making browser automation a more reliable approach.
- Product availability and page structure may change over time, requiring updates to the scraping logic.

## Disclaimer

This project is intended for educational and learning purposes only. Please respect the target website's Terms of Service and avoid excessive automated requests.

## Author

**Alokesh Ghosh**

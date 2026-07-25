from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from bs4 import BeautifulSoup
import pandas as pd
import argparse
import time

def scrape(search):

    url = f"https://mdcomputers.in/?route=product/search&search={search.replace(' ','+')}"

    options = webdriver.ChromeOptions()

    options.add_argument("--start-maximized")
    options.add_argument("--disable-blink-features=AutomationControlled")

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )

    driver.get(url)

    time.sleep(5)

    soup = BeautifulSoup(driver.page_source, "html.parser")

    driver.quit()

    products = []

    cards = soup.select("div.retrinapro-productlist-all_products_design")

    print("Products Found:", len(cards))

    for card in cards:

        title = card.select_one("h3.product-entities-title a")
        img = card.select_one("a.product-image-link img")
        price = card.select_one("span.price")

        products.append({
            "Name": title.get_text(strip=True) if title else "",
            "Price": " ".join(price.stripped_strings) if price else "",
            "Product URL": title["href"] if title else "",
            "Image": img["src"] if img else ""
        })

    df = pd.DataFrame(products)

    print(df)

    filename = search.replace(" ","_") + ".csv"

    df.to_csv(filename,index=False)

    print(f"\nSaved {len(df)} products to {filename}")


if __name__ == "__main__":

    parser = argparse.ArgumentParser()

    parser.add_argument("--search", required=True)

    args = parser.parse_args()

    scrape(args.search)
import requests
import re
from bs4 import BeautifulSoup
import pandas as pd
from datetime import datetime

URL = "http://books.toscrape.com/catalogue/category/books/science_22/index.html"

def scrape_books():
    print(f"Начинаю сканирование сайта: {URL}")
    
    headers = {"User-Agent": "Mozilla/5.0"}
    response = requests.get(URL, headers=headers)
    
    if response.status_code != 200:
        print("Ошибка доступа к сайту. Код ответа:", response.status_code)
        return

    soup = BeautifulSoup(response.text, "html.parser")
    
    books = soup.find_all("article", class_="product_pod")
    
    parsed_data = []
    
    for book in books:
        title = book.h3.a["title"]
        
        price_text = book.find("p", class_="price_color").text
        clean_price = re.sub(r'[^\d.]', '', price_text)
        price = float(clean_price)
        
        stock_text = book.find("p", class_="instock availability").text.strip()
        in_stock = True if "In stock" in stock_text else False
        
        current_time = datetime.now().strftime("%Y-%m-%d %H:%M")
        
        parsed_data.append({
            "Дата проверки": current_time,
            "Название книги": title,
            "Цена (£)": price,
            "В наличии": "Да" if in_stock else "Нет"
        })
        
    if parsed_data:
        df = pd.DataFrame(parsed_data)
        file_name = "competitor_prices.csv"
        df.to_csv(file_name, index=False, encoding="utf-8")
        print(f"Успешно собрано {len(parsed_data)} товаров")
        print(f"Данные сохранены в файл: {file_name}")
    else:
        print("Не удалось найти товары на странице(")

if __name__ == "__main__":
    scrape_books()
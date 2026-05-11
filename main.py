import requests
from bs4 import BeautifulSoup

url = "http://books.toscrape.com/"

response = requests.get(url)

if response.status_code == 200:
    soup = BeautifulSoup(response.text, "html.parser")

    books = soup.find_all("h3")

    print("\n===== СПИСОК КНИГ =====\n")

    number = 1

    for book in books:
        title = book.a["title"]

        print(f"{number}. {title}")
        print("-" * 40)

        number += 1

else:
    print("Ошибка подключения к сайту")
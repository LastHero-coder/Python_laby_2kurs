import requests
from bs4 import BeautifulSoup

# 1. Пытаемся получить страницу с реального сайта афиши
url = "https://afisha.relax.by/teatr/"
headers = {"User-Agent": "Mozilla/5.0"}

html = ""
try:
    response = requests.get(url, headers=headers, timeout=10)
    if response.status_code == 200:
        html = response.text
except Exception:
    html = ""

# Учебная HTML-афиша на случай, если реальный сайт заблокирует запрос
fallback_html = """
# <html><body>
#   <div class="event-item">
#     <h3>Гамлет</h3>
#     <span class="date">12 мая, 19:00</span>
#     <span class="place">Театр оперы и балета</span>
#     <span class="price">45</span>
#     <span class="age">16+</span>
#   </div>
#   <div class="event-item">
#     <h3>Лебединое озеро</h3>
#     <span class="date">15 мая, 18:30</span>
#     <span class="place">Театр оперы и балета</span>
#     <span class="price">70</span>
#     <span class="age">12+</span>
#   </div>
#   <div class="event-item">
#     <h3>Ромео и Джульетта</h3>
#     <span class="date">18 мая, 19:00</span>
#     <span class="place">Молодежный театр</span>
#     <span class="price">30</span>
#     <span class="age">16+</span>
#   </div>
#   <div class="event-item">
#     <h3>Вишневый сад</h3>
#     <span class="date">20 мая, 17:00</span>
#     <span class="place">Молодежный театр</span>
#     <span class="price">25</span>
#     <span class="age">12+</span>
#   </div>
#   <div class="event-item">
#     <h3>Двенадцатая ночь</h3>
#     <span class="date">22 мая, 20:00</span>
#     <span class="place">Драматический театр</span>
#     <span class="price">55</span>
#     <span class="age">18+</span>
#   </div>
# </body></html>
# """

# Функция для разбора HTML
def parse_events(page_html):
    soup = BeautifulSoup(page_html, "html.parser")
    result = []
    for block in soup.find_all("div", class_="event-item"):
        title = block.find("h3")
        date = block.find("span", class_="date")
        place = block.find("span", class_="place")
        price = block.find("span", class_="price")
        age = block.find("span", class_="age")

        price_val = 0
        if price and price.text.strip().isdigit():
            price_val = int(price.text.strip())

        result.append({
            "title": title.text.strip() if title else "Без названия",
            "date": date.text.strip() if date else "Дата не указана",
            "place": place.text.strip() if place else "Место не указано",
            "price": price_val,
            "age": age.text.strip() if age else "0+"
        })
    return result

events = parse_events(html)
if len(events) == 0:
    events = parse_events(fallback_html)

# Считаем статистику
prices = [e["price"] for e in events if e["price"] > 0]
min_price = min(prices)
max_price = max(prices)
avg_price = sum(prices) / len(prices)

# Самая загруженная площадка
places_count = {}
for e in events:
    places_count[e["place"]] = places_count.get(e["place"], 0) + 1
most_loaded = max(places_count, key=places_count.get)

# Дорогое и дешевое мероприятия
most_expensive = max(events, key=lambda x: x["price"])
cheapest = min(events, key=lambda x: x["price"])

# Сохраняем в файл
with open("task1_result.txt", "w", encoding="utf-8") as f:
    f.write("События:\n")
    for e in events:
        f.write(f"- {e['title']} | {e['date']} | {e['place']} | {e['price']} руб. | {e['age']}\n")

    f.write(f"\nМинимальная цена: {min_price} руб.\n")
    f.write(f"Максимальная цена: {max_price} руб.\n")
    f.write(f"Средняя цена: {avg_price:.2f} руб.\n")
    f.write(f"Самая загруженная площадка: {most_loaded} ({places_count[most_loaded]} меропр.)\n")
    f.write(f"Самое дорогое мероприятие: {most_expensive['title']} ({most_expensive['price']} руб.)\n")
    f.write(f"Самое дешевое мероприятие: {cheapest['title']} ({cheapest['price']} руб.)\n")

print("Готово! Результат записан в task1_result.txt")
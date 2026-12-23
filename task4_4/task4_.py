import os
import numpy as np
import pandas as pd
import plotly.express as px

TEMPLATE = "plotly_white"
LOCAL_CSV = os.path.join("task4_4", "supermarket_sales.csv")

# Список зеркал датасета Supermarket Sales (Kaggle) на GitHub
URLS = [
    "https://raw.githubusercontent.com/plotly/datasets/master/supermarket_Sales.csv",
    "https://raw.githubusercontent.com/DataScienceRoadMap/DataSets/master/supermarket_sales.csv",
]

df = None

# 1. Загрузка датасета: сначала пробуем скачать, иначе берём локальный файл
for url in URLS:
    try:
        df = pd.read_csv(url)
        print(f"Датасет загружен по ссылке: {url}")
        break
    except Exception as e:
        print(f"Не удалось скачать {url}: {e}")

if df is None:
    if os.path.exists(LOCAL_CSV):
        df = pd.read_csv(LOCAL_CSV)
        print(f"Датасет загружен локально: {LOCAL_CSV}")
    else:
        print("Ссылки недоступны, генерирую локальный аналог датасета Supermarket Sales...")
        np.random.seed(42)
        n = 300
        cities = ["Yangon", "Mandalay", "Naypyitaw"]
        product_lines = [
            "Health and beauty", "Electronic accessories", "Home and lifestyle",
            "Sports and travel", "Food and beverages", "Fashion accessories"
        ]
        df = pd.DataFrame({
            "Invoice ID": [f"{i:03d}-{np.random.randint(10,99)}-{np.random.randint(1000,9999)}" for i in range(n)],
            "Branch": np.random.choice(["A", "B", "C"], n),
            "City": np.random.choice(cities, n),
            "Customer type": np.random.choice(["Member", "Normal"], n),
            "Gender": np.random.choice(["Female", "Male"], n),
            "Product line": np.random.choice(product_lines, n),
            "Unit price": np.round(np.random.uniform(10, 100, n), 2),
            "Quantity": np.random.randint(1, 10, n),
            "Tax 5%": np.round(np.random.uniform(0.5, 50, n), 2),
            "Date": pd.date_range("2024-01-01", periods=n, freq="D").astype(str),
            "Time": [f"{np.random.randint(10,21)}:{np.random.randint(0,60):02d}" for _ in range(n)],
            "Payment": np.random.choice(["Ewallet", "Cash", "Credit card"], n),
            "Rating": np.round(np.random.uniform(4, 10, n), 1),
        })
        df["Total"] = np.round(df["Unit price"] * df["Quantity"] + df["Tax 5%"], 2)
        df["cogs"] = np.round(df["Unit price"] * df["Quantity"], 2)
        df["gross income"] = df["Tax 5%"]
        df["gross margin percentage"] = 4.76
        # Специально добавим немного пропусков и дубликатов для демонстрации обработки
        df.loc[0:4, "Rating"] = np.nan
        df.loc[5:7, "Product line"] = np.nan
        df = pd.concat([df, df.iloc[:5]], ignore_index=True)
        os.makedirs("task4_4", exist_ok=True)
        df.to_csv(LOCAL_CSV, index=False)
        print(f"Создан локальный файл: {LOCAL_CSV}")

# 2. Изучение данных
print("\nПервые 5 строк:")
print(df.head())

print("\nТипы данных:")
print(df.dtypes)

print("\nОписательная статистика:")
print(df.describe(include="all"))

# 3. Обработка пропущенных значений
print("\nПропуски до обработки:")
print(df.isnull().sum())

for col in df.columns:
    # Если столбец уже числовой — заполняем медианой
    if pd.api.types.is_numeric_dtype(df[col]):
        df[col] = df[col].fillna(df[col].median())
    else:
        # Пытаемся преобразовать object-столбец в число
        converted = pd.to_numeric(df[col], errors='coerce')
        if converted.notna().sum() > 0:
            # Если хотя бы часть значений стала числом — заполняем медианой
            df[col] = converted.fillna(converted.median())
        else:
            # Если столбец полностью текстовый — заполняем модой (самым частым значением)
            df[col] = df[col].fillna(df[col].mode()[0])

print("\nПропуски после обработки:")
print(df.isnull().sum())
# 4. Удаление дубликатов
before = df.shape[0]
df = df.drop_duplicates()
print(f"\nУдалено дубликатов: {before - df.shape[0]}, размер после: {df.shape}")

# 5. Матрица корреляции
num_cols = df.select_dtypes(include=["number"]).columns
corr_matrix = df[num_cols].corr()
print("\nМатрица корреляции:")
print(corr_matrix.round(2))

# 6. Новый числовой столбец — цена за единицу товара
df["Price_per_unit"] = df["Total"] / df["Quantity"]

# 7. Статистика по главному категориальному признаку (Product line)
grouped = df.groupby("Product line")["Total"].agg(["count", "mean", "median"])
print("\nСтатистика по Product line (count, mean, median):")
print(grouped.round(2))

# 8. Сводная таблица: средний чек по городу и категории товара
pivot = df.pivot_table(
    values="Total",
    index="City",
    columns="Product line",
    aggfunc="mean"
)
print("\nСводная таблица (средний чек City x Product line):")
print(pivot.round(2))

# 9. Фильтрация и топ-5 лучших чеков (например, среди Member)
filtered = df[df["Customer type"] == "Member"]
top5 = filtered.nlargest(5, "Total")
print("\nТоп-5 чеков среди Member:")
print(top5[["City", "Product line", "Total"]])

# ================= ГРАФИКИ PLOTLY =================

# 10. Столбчатая диаграмма на основе сводной таблицы (средний чек по городам)
pivot_city = df.pivot_table(values="Total", index="City", aggfunc="mean").reset_index()
fig1 = px.bar(
    pivot_city,
    x="City",
    y="Total",
    text="Total",
    title="Средний чек по городам (на основе сводной таблицы)",
    labels={"City": "Город", "Total": "Средний чек"},
    template=TEMPLATE
)
fig1.update_traces(texttemplate="%{text:.2f}", textposition="outside")
fig1.show()

# 11. Распределение метрики по категориям (Boxplot)
fig2 = px.box(
    df,
    x="Product line",
    y="Total",
    color="Gender",
    title="Распределение суммы чека по категориям и полу",
    labels={
        "Product line": "Категория товара",
        "Total": "Сумма чека",
        "Gender": "Пол"
    },
    template=TEMPLATE
)
fig2.show()

# 12. Линейный график продаж по датам (динамика по дням)
df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
daily = df.dropna(subset=["Date"]).groupby("Date")["Total"].sum().reset_index()

fig3 = px.line(
    daily,
    x="Date",
    y="Total",
    title="Динамика суммы продаж по дням",
    labels={"Date": "Дата", "Total": "Сумма продаж"},
    template=TEMPLATE
)
fig3.show()

# 13. Тепловая карта сводной таблицы
fig4 = px.imshow(
    pivot,
    text_auto=".1f",
    title="Тепловая карта: средний чек по городам и категориям",
    labels=dict(x="Категория товара", y="Город", color="Средний чек"),
    template=TEMPLATE
)
fig4.show()
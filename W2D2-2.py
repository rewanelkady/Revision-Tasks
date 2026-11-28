import sqlite3
import requests

con = sqlite3.connect("store.db")
cur = con.cursor()

cur.execute("DROP TABLE IF EXISTS products")

con.execute("""CREATE TABLE IF NOT EXISTS products (
id INTEGER PRIMARY KEY,
name TEXT,
category TEXT,
price REAL )
""")

url = "https://jsonplaceholder.typicode.com/posts"
response = requests.get(url)
print("Status Code:", response.status_code)

print("-"*20)

if response.status_code == 200 :
    data = response.json()
    api_products = [
        (item["title"], item["body"], item["userId"])
        for item in data
        ]

    cur.executemany(" INSERT OR IGNORE INTO products (name ,category ,price) VALUES (?,?,?) " , api_products)

    con.commit()

    cur.execute("SELECT * FROM products WHERE price = ? " , ("1",))
    data = cur.fetchall()
    print(data)

    print("-"*20)

    cur.execute (" SELECT * FROM products ORDER BY price DESC ")
    data = cur.fetchall()
    print(data)
    print("-"*20)

else :
    print("Failed to fetch data:", response.status_code)


con.close()

# الـ posts في JSONPlaceholder فيها حقول زي userId, id, title, body
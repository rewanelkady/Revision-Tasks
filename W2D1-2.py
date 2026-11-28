import sqlite3

con = sqlite3.connect("store.db")
cur = con.cursor()

cur.execute("DROP TABLE IF EXISTS products")

con.execute("""CREATE TABLE IF NOT EXISTS products (
id INTEGER PRIMARY KEY,
name TEXT,
category TEXT,
price REAL )
""")

product = [
('P1',"c1",100),
('P2',"c2",200),
('P3',"c3",50),
('P4',"c4",75),
('P5',"c5",80),
]
print("_________1_________")
cur.executemany(" INSERT INTO products (name ,category ,price) VALUES (?,?,?) " , product)
cur.execute("SELECT * FROM products")
data = cur.fetchall()
print(data)

print("_________2_________")
cur.execute("SELECT * FROM products WHERE category= ? " , ("c1",))
data = cur.fetchall()
print(data)

print("_________3_________")
cur.execute (" SELECT * FROM products ORDER BY price DESC ")
data = cur.fetchall()
print(data)

con.commit()
con.close()
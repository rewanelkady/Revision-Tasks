# استدعي المكتبه
import sqlite3

# انشأ الداتابيز واتصل بيها 
con = sqlite3.connect("store.db")

# اكتب داله عشان ابدا انفذ الاوامر 
cur = con.cursor()

# كود بيمسح القديم كل مره ويبدا من جديد
cur.execute("DROP TABLE IF EXISTS store")

# انشأ جدول جوا قاعده البيانات 
cur.execute ("""
CREATE TABLE IF NOT EXISTS store (
id INTEGER PRIMARY KEY ,
name TEXT ,
category TEXT , 
price REAL 
) 
""")

# هدخل 5 منتجات للجدول 
product = [
("Wireless Mouse","Electronics",250),
("Coffee Mug","Kitchen",150),
("Notebook","Stationery",50),
("Water Bottle","Sports",100),
("Phone Case","Accessories",30),
]
cur.executemany("INSERT INTO store (name,category,price) values (?,?,?)" , product)

print("-" * 20)

# نقرأ البيانات 
cur.execute("SELECT * FROM store")
# نجيب البيانات من الداتا 
data = cur.fetchall()
# نطبع البيانات
print(data)

print("-" * 20)

# هنسترجع بعض البيانات التابعة لفئه معينه
cur.execute ("SELECT * FROM store WHERE category= ? " , ("Electronics",))
# نجيب البيانات من الداتا 
data = cur.fetchall()
# نطبع البيانات
print(data)

print("-" * 20)

# هنرجع البيانات حسب ترتيب معين
cur.execute("SELECT * FROM store ORDER BY price DESC")
# نجيب البيانات من الداتا 
data = cur.fetchall()
# نطبع البيانات
print(data)

print("-" * 20)

# نحفظ التغيير
con.commit()
# نقفل الاتصال
con.close()
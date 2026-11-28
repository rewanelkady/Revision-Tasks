from flask import Flask ,request
import sqlite3

app = Flask(__name__)

con = sqlite3.connect("info.dp")
cur = con.cursor()

cur.execute("DROP TABLE IF EXISTS info")
con.execute("""CREATE TABLE IF NOT EXISTS info (
id INTEGER PRIMARY KEY,
name TEXT ,
num_phone INTEGER
)""")

con.commit()
con.close()

@app.route("/webhook",methods=["post"])
def re_webhook():
    data = request.get_json()
    print("Received JSON:", data)

    id = data.get("id")
    name = data.get("name")
    num_phone = data.get("num_phone")

    con = sqlite3.connect("info.dp")
    cur = con.cursor()
    cur.execute("INSERT OR REPLACE INTO info (id ,name ,num_phone) VALUES(? ,? ,?) ", (id ,name ,num_phone))

    cur.execute("SELECT * FROM info")
    data = cur.fetchall()
    print("Current DB rows:" , data)

    con.commit()
    con.close()

    return {

        "status": "received"
    }

if __name__ == "__main__" :
    app.run(debug = True)

# استخدام أداة webhook.site أو Postman لإرسال POST request تجريبي للـ Endpoint بتاعك والتأكد إنه شغال.


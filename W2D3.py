import json
import sqlite3
from flask import Flask, request

app = Flask(__name__)

DB_NAME = "store.db"


def create_database():
  con = sqlite3.connect(DB_NAME)
  cur = con.cursor()
  cur.execute("""
        CREATE TABLE IF NOT EXISTS webhook1a_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            received_data TEXT,
            timestamp TEXT
        )
        """)
  con.commit()
  con.close()


@app.route("/webhook", methods=["POST"])
def recieve_webhook():
  data = request.get_json(silent=True) or {}
  print("Incoming JSON:", data)

  item_id = data.get("id")
  raw_received = data.get("received_data", data)
  received_data = (
      json.dumps(raw_received, ensure_ascii=False)
      if isinstance(raw_received, (dict, list))
      else str(raw_received)
  )
  timestamp = str(data.get("timestamp", ""))

  con = sqlite3.connect(DB_NAME)
  cur = con.cursor()
  cur.execute(
      "INSERT INTO webhook1a_logs (id, received_data, timestamp) VALUES (?, ?, ?)",
      (item_id, received_data, timestamp),
  )
  con.commit()
  con.close()

  return {"status": "received", "message": "Data Saved Successfully"}, 200


if __name__ == "__main__":
  create_database()
  app.run(debug=True)
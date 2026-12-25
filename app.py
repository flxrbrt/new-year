import sqlite3
from flask import Flask, render_template, request, redirect

app = Flask(__name__)

def query(sql, values=()):
    db = sqlite3.connect("greetings.db")
    db.row_factory = sqlite3.Row
    rows = db.execute(sql, values).fetchall()
    db.commit()
    db.close()
    return rows

query("CREATE TABLE IF NOT EXISTS greetings (id INTEGER PRIMARY KEY, name TEXT, message TEXT)")

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        query("INSERT INTO greetings (name, message) VALUES (?, ?)",
              (request.form["name"], request.form["message"]))
        return redirect("/")
    greetings = query("SELECT * FROM greetings")
    return render_template("index.html", greetings=greetings)

@app.route("/delete/<int:id>", methods=["POST"])
def delete(id):
    query("DELETE FROM greetings WHERE id = ?", (id,))
    return redirect("/")
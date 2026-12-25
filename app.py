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

@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit(id):
    if request.method == "POST":
        query("UPDATE greetings SET name = ?, message = ? WHERE id = ?",
                (request.form["name"], request.form["message"], id))
        return redirect("/")
    rows = query("SELECT * FROM greetings WHERE id = ?", (id,))
    if not rows:
        return redirect("/")
    return render_template("edit.html", greeting=rows[0])
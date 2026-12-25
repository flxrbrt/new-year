from flask import Flask, render_template, request, redirect

app = Flask(__name__)
greetings = []

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        greetings.append({
            "name": request.form["name"],
            "message": request.form["message"],
        })
        return redirect("/")
    return render_template("index.html", greetings=greetings)
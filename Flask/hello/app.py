from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def index():
    if request.method == "POST":
          return render_template("greet.html", name=request.args.get("name", "World"))
    else:
    return render_template("index.html")

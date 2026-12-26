import os

from cs50 import SQL
from flask import Flask, flash, jsonify, redirect, render_template, request, session

# Configure application
app = Flask(__name__)

# Ensure templates are auto-reloaded
app.config["TEMPLATES_AUTO_RELOAD"] = True

# Configure CS50 Library to use SQLite database
db = SQL("sqlite:///birthdays.db")


@app.after_request
def after_request(response):
    """Ensure responses aren't cached"""
    response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"
    response.headers["Expires"] = 0
    response.headers["Pragma"] = "no-cache"
    return response


@app.route("/", methods=["GET", "POST"])
def index():

    if request.method == "POST":
        var_name = request.form.get("name")
        var_month = request.form.get("month")
        var_day = request.form.get("day")

        if not var_name or not var_month or not var_day:
            return redirect("/")

        db.execute("INSERT INTO birthdays (name, month, day) VALUES (?, ?, ?)", var_name, var_month, var_day)


        return redirect("/")

    else:

        birthdays = db.execute("SELECT * FROM birthdays")

        return render_template("index.html", itens=birthdays)

@app.route("/delete", methods=["POST"])
def delete():
    var_delete = request.form.get("id")

    if not var_delete:
        return redirect("/")
    db.execute("DELETE FROM birthdays WHERE id = ?", var_delete)
    return redirect("/")




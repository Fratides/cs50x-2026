import os

from cs50 import SQL
from flask import Flask, flash, redirect, render_template, request, session
from flask_session import Session
from werkzeug.security import check_password_hash, generate_password_hash

from helpers import apology, login_required, lookup, usd

# Configure application
app = Flask(__name__)

# Custom filter
app.jinja_env.filters["usd"] = usd

# Configure session to use filesystem (instead of signed cookies)
app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem"
Session(app)

# Configure CS50 Library to use SQLite database
db = SQL("sqlite:///finance.db")


@app.after_request
def after_request(response):
    """Ensure responses aren't cached"""
    response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"
    response.headers["Expires"] = 0
    response.headers["Pragma"] = "no-cache"
    return response


@app.route("/")
@login_required
def index():

    rows = db.execute("SELECT symbol, SUM(shares) AS total_shares FROM transactions WHERE user_id = ? GROUP BY symbol HAVING total_shares > 0", session["user_id"])

    portfolio = []
    total_acoes = 0

    for row in rows:
        acao = lookup(row["symbol"])
        valor_total = acao["price"] * row["total_shares"]
        total_acoes += valor_total
        portfolio.append({"symbol": row["symbol"], "name": acao["name"], "shares": row["total_shares"], "price": acao["price"], "total": valor_total})

    users_rows = db.execute("SELECT cash FROM users WHERE id = ?", session["user_id"])
    cash = users_rows[0]["cash"]
    grand_total = cash + total_acoes

    return render_template("index.html", portfolio=portfolio, cash=cash, grand_total=grand_total)


@app.route("/buy", methods=["GET", "POST"])
@login_required
def buy():
    if request.method == "POST":
        var_symbol_buy = request.form.get("symbol")
        var_shares_buy = request.form.get("shares")

        if not var_symbol_buy or not var_shares_buy:
            return apology("Simbolo Invalido", 400)

        acao = lookup(var_symbol_buy)

        if not acao:
            return apology("Simbolo Invalido", 400)

        try:
            shares = int(var_shares_buy)
        except ValueError:
            return apology("Quantidade Invalida", 400)

        if shares <= 0:
            return apology("A Quantidade deve ser maior que 0", 400)

        rows = db.execute("SELECT cash FROM users WHERE id = ?", session["user_id"])

        custo = acao["price"] * shares

        if custo > rows[0]["cash"]:
            return apology("Saldo insuficiente", 400)

        db.execute(
            "INSERT INTO transactions (user_id, symbol, shares, price) VALUES (?, ?, ?, ?)",
            session["user_id"],
            acao["symbol"],
            shares,
            acao["price"],
        )
        db.execute(
            "UPDATE users SET cash = cash - ? WHERE id = ?",
            custo,
            session["user_id"],
        )

        return redirect("/")

    else:
        return render_template("buy.html")

@app.route("/history")
@login_required
def history():

    rows = db.execute("SELECT * FROM transactions WHERE user_id = ? ORDER BY timestamp DESC", session["user_id"])
    return render_template("history.html", transactions=rows)

@app.route("/cash", methods=["GET", "POST"])
@login_required
def cash():

    if request.method == "POST":

        var_cash = request.form.get("cash")

        try:
            cash = float(var_cash)
        except (ValueError, TypeError):
            return apology("Valor inválido", 400)

        if cash <= 0:
            return apology("O valor deve ser positivo", 400)

        db.execute(
            "UPDATE users SET cash = cash + ? WHERE id = ?", cash, session["user_id"]
            )

        flash("Saldo adicionado com sucesso!")
        return redirect("/")

    else:
        return render_template("cash.html")




@app.route("/login", methods=["GET", "POST"])
def login():
    """Log user in"""

    # Forget any user_id
    session.clear()

    # User reached route via POST (as by submitting a form via POST)
    if request.method == "POST":
        # Ensure username was submitted
        if not request.form.get("username"):
            return apology("must provide username", 403)

        # Ensure password was submitted
        elif not request.form.get("password"):
            return apology("must provide password", 403)

        # Query database for username
        rows = db.execute(
            "SELECT * FROM users WHERE username = ?", request.form.get("username")
        )

        # Ensure username exists and password is correct
        if len(rows) != 1 or not check_password_hash(
            rows[0]["hash"], request.form.get("password")
        ):
            return apology("invalid username and/or password", 403)

        # Remember which user has logged in
        session["user_id"] = rows[0]["id"]

        # Redirect user to home page
        return redirect("/")

    # User reached route via GET (as by clicking a link or via redirect)
    else:
        return render_template("login.html")


@app.route("/logout")
def logout():

    # Forget any user_id
    session.clear()

    # Redirect user to login form
    return redirect("/")


@app.route("/quote", methods=["GET", "POST"])
@login_required
def quote():
    if request.method == "POST":
        var_symbol = request.form.get("symbol")

        if not var_symbol:
            return apology("Digite um símbolo", 400)

        acao = lookup(var_symbol)

        if not acao:
            return apology("Símbolo Inválido", 400)

        return render_template("quoted.html", name=acao["name"], symbol=acao["symbol"], price=acao["price"])

    else:
        return render_template("quote.html")


@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":
        var_name = request.form.get("username")
        var_password = request.form.get("password")
        var_confirm = request.form.get("confirmation")

        if not var_name or not var_password or not var_confirm:
            return apology("Preencha todos os Campos", 400)

        if var_password != var_confirm:
            return apology("Senha diferentes uma da outra", 400)

        hash_senha = generate_password_hash(var_password)

        try:
            novo_id = db.execute("INSERT INTO users (username, hash) VALUES(?, ?)", var_name, hash_senha)

        except ValueError:
            return apology("Usuario Cadastrado", 400)

        session["user_id"] = novo_id
        return redirect("/")
    else:
        return render_template("register.html")



@app.route("/sell", methods=["GET", "POST"])
@login_required
def sell():

    if request.method == "POST":

        var_symbol = request.form.get("symbol")
        var_shares_sell = request.form.get("shares")

        if not var_symbol:
            return apology("Selecione uma ação", 400)

        try:
            shares = int(var_shares_sell)
        except (ValueError, TypeError):
            return apology("Quantidade inválida", 400)

        if shares <= 0:
            return apology("Quantidade inválida", 400)

        rows = db.execute("SELECT SUM(shares) AS total_shares FROM transactions WHERE user_id = ? AND symbol = ?",session["user_id"],var_symbol)

        if not rows or rows[0]["total_shares"] is None or rows[0]["total_shares"] < shares:
            return apology("Ações insuficientes", 400)

        acao = lookup(var_symbol)

        if acao is None:
            return apology("Ação não encontrada", 400)

        valor_venda = acao["price"] * shares

        db.execute("INSERT INTO transactions (user_id, symbol, shares, price) VALUES (?, ?, ?, ?)",session["user_id"], var_symbol, -shares, acao["price"])

        db.execute("UPDATE users SET cash = cash + ? WHERE id = ?",valor_venda,
 session["user_id"])

        return redirect("/")

    else:

        rows = db.execute("SELECT symbol FROM transactions WHERE user_id = ? GROUP BY symbol HAVING SUM(shares) > 0",session["user_id"])

        symbols = [row["symbol"] for row in rows]

        return render_template("sell.html", symbols=symbols)

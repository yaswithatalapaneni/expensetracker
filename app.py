import os
import sqlite3
import webbrowser
from flask import Flask, render_template, request, redirect, url_for
from threading import Timer

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "expense.db")


def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


@app.route("/", methods=["GET", "POST"])
def index():
    conn = get_db_connection()

    if request.method == "POST":
        amount = float(request.form["amount"])
        details = request.form["details"]
        category = request.form["category"]
        date = request.form["date"]

        conn.execute(
            "INSERT INTO expenses (amount, details, category, date) VALUES (?, ?, ?, ?)",
            (amount, details, category, date)
        )
        conn.commit()
        return redirect(url_for("index"))

    search_query = request.args.get("search", "")

    if search_query:
        expenses = conn.execute(
            "SELECT * FROM expenses WHERE category LIKE ? OR details LIKE ? ORDER BY date DESC",
            (f"%{search_query}%", f"%{search_query}%")
        ).fetchall()
    else:
        expenses = conn.execute("SELECT * FROM expenses ORDER BY date DESC").fetchall()

    # Chart data
    categories = {}
    for row in expenses:
        categories[row["category"]] = categories.get(row["category"], 0) + row["amount"]

    chart_data = {
        "labels": list(categories.keys()),
        "amounts": list(categories.values())
    }

    # Total expenses
    total = sum([row["amount"] for row in expenses])

    conn.close()

    return render_template(
        "index.html",
        expenses=expenses,
        search_query=search_query,
        total=total,
        chart_data=chart_data
    )


@app.route("/delete/<int:id>")
def delete(id):
    conn = get_db_connection()
    conn.execute("DELETE FROM expenses WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    return redirect(url_for("index"))


def open_browser():
    webbrowser.open_new("http://127.0.0.1:5000/")


if __name__ == "__main__":
    Timer(1, open_browser).start()
    app.run(debug=True)

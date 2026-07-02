from datetime import datetime
from flask import Flask, render_template, request, redirect
import sqlite3
from database import create_database

app = Flask(__name__)

create_database()

@app.route("/")
def home():

    search = request.args.get("search")

    conn = sqlite3.connect("grocery.db")
    cursor = conn.cursor()

    if search:
        cursor.execute(
            "SELECT * FROM grocery WHERE item_name LIKE ?",
            ('%' + search + '%',)
        )
    else:
        cursor.execute("SELECT * FROM grocery")

    items = cursor.fetchall()

    total_items = len(items)

    low_stock = 0
    expired = 0
    shopping_list = []

    today = datetime.today().strftime("%Y-%m-%d")

    for item in items:

        if item[3] <= 5:
            low_stock += 1
            shopping_list.append(item)

        if item[5] < today:
            expired += 1

    conn.close()

    return render_template(
        "index.html",
        items=items,
        today=today,
        total_items=total_items,
        low_stock=low_stock,
        expired=expired,
        shopping_list=shopping_list
    )


@app.route("/add", methods=["POST"])
def add():

    item_name = request.form["item_name"]
    category = request.form["category"]
    quantity = request.form["quantity"]
    price = request.form["price"]
    expiry_date = request.form["expiry_date"]

    conn = sqlite3.connect("grocery.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO grocery
        (item_name, category, quantity, price, expiry_date)
        VALUES (?, ?, ?, ?, ?)
    """, (item_name, category, quantity, price, expiry_date))

    conn.commit()
    conn.close()

    return redirect("/")


@app.route("/delete/<int:id>")
def delete(id):

    conn = sqlite3.connect("grocery.db")
    cursor = conn.cursor()

    cursor.execute("DELETE FROM grocery WHERE id=?", (id,))

    conn.commit()
    conn.close()

    return redirect("/")


@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit(id):

    conn = sqlite3.connect("grocery.db")
    cursor = conn.cursor()

    if request.method == "POST":

        item_name = request.form["item_name"]
        category = request.form["category"]
        quantity = request.form["quantity"]
        price = request.form["price"]
        expiry_date = request.form["expiry_date"]

        cursor.execute("""
            UPDATE grocery
            SET item_name=?,
                category=?,
                quantity=?,
                price=?,
                expiry_date=?
            WHERE id=?
        """, (
            item_name,
            category,
            quantity,
            price,
            expiry_date,
            id
        ))

        conn.commit()
        conn.close()

        return redirect("/")

    cursor.execute("SELECT * FROM grocery WHERE id=?", (id,))
    item = cursor.fetchone()

    conn.close()

    return render_template("edit.html", item=item)


if __name__ == "__main__":
    app.run(debug=True)
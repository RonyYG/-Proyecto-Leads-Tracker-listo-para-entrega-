from flask import Flask, render_template, request, redirect
import pymysql
from config import DB_HOST, DB_USER, DB_PASS, DB_NAME

app = Flask(__name__)

# Conexión usando config.py
db = pymysql.connect(
    host=DB_HOST,
    user=DB_USER,
    password=DB_PASS,
    database=DB_NAME
)


@app.route("/")
def index():
    cursor = db.cursor()
    cursor.execute("SELECT * FROM leads")
    leads = cursor.fetchall()
    return render_template("index.html", leads=leads)

@app.route("/save", methods=["POST"])
def save():
    nombre = request.form["name"]
    correo = request.form["email"]
    telefono = request.form["phone"]
    interes = request.form["service"]

    cursor = db.cursor()
    sql = "INSERT INTO leads(nombre, correo, telefono, interes) VALUES (%s, %s, %s, %s)"
    cursor.execute(sql, (nombre, correo, telefono, interes))
    db.commit()

    return redirect("/")

@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit(id):
    cursor = db.cursor()
    if request.method == "POST":
        nombre = request.form["name"]
        correo = request.form["email"]
        telefono = request.form["phone"]
        interes = request.form["service"]

        sql = "UPDATE leads SET nombre=%s, correo=%s, telefono=%s, interes=%s WHERE id=%s"
        cursor.execute(sql, (nombre, correo, telefono, interes, id))
        db.commit()
        return redirect("/")

    cursor.execute("SELECT * FROM leads WHERE id=%s", (id,))
    lead = cursor.fetchone()
    return render_template("edit.html", lead=lead)

@app.route("/delete/<int:id>")
def delete(id):
    cursor = db.cursor()
    cursor.execute("DELETE FROM leads WHERE id=%s", (id,))
    db.commit()
    return redirect("/")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)


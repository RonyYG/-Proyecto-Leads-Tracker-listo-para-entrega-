from flask import Blueprint, render_template, request, redirect
from app import mysql

main = Blueprint("main", __name__)

@main.route("/")
def index():
    return render_template("index.html")

@main.route("/save", methods=["POST"])
def save():
    name = request.form["name"]
    email = request.form["email"]
    phone = request.form["phone"]
    service = request.form["service"]
    
    cur = mysql.connection.cursor()
    cur.execute("INSERT INTO leads (nombre, correo, telefono, interes) VALUES (%s,%s,%s,%s)",
                (name, email, phone, service))
    mysql.connection.commit()
    cur.close()
    
    return redirect("/")

@main.route("/leads")
def leads():
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM leads")
    data = cur.fetchall()
    cur.close()
    return render_template("leads.html", leads=data)


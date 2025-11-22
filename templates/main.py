from flask import Flask, render_template, request, redirect
import pymysql

app = Flask(__name__)

# Conexión a RDS
db = pymysql.connect(
    host="leadsdb.cp8xu1bazhei.us-east-1.rds.amazonaws.com",
    user="webuser",
    password="yactayo2025",
    database="cloudcontacts"
)

@app.route("/")
def index():
    cursor = db.cursor()
    cursor.execute("SELECT * FROM leads")
    leads = cursor.fetchall()
    return render_template("index.html", leads=leads)

@app.route("/save", methods=["POST"])
def save():
    name = request.form["name"]
    email = request.form["email"]
    phone = request.form["phone"]
    service = request.form["service"]

    cursor = db.cursor()
    sql = "INSERT INTO leads(nombre,correo,telefono,interes) VALUES (%s,%s,%s,%s)"
    cursor.execute(sql, (name, email, phone, service))
    db.commit()

    return redirect("/")

@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit(id):
    cursor = db.cursor()
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        phone = request.form["phone"]
        service = request.form["service"]
        sql = "UPDATE leads SET nombre=%s, correo=%s, telefono=%s, interes=%s WHERE id=%s"
        cursor.execute(sql, (name, email, phone, service, id))
        db.commit()
        return redirect("/")
    else:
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


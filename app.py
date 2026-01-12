from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect("database.db")
    c = conn.cursor()

    c.execute("""CREATE TABLE IF NOT EXISTS appointments (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        doctor TEXT,
        date TEXT,
        time TEXT
    )""")

    c.execute("""CREATE TABLE IF NOT EXISTS medicines (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        time TEXT,
        days INTEGER
    )""")

    conn.commit()
    conn.close()

init_db()

@app.route("/")
def index():
    conn = sqlite3.connect("database.db")
    c = conn.cursor()

    appointments = c.execute("SELECT * FROM appointments").fetchall()
    medicines = c.execute("SELECT * FROM medicines").fetchall()

    conn.close()

    return render_template("index.html", appointments=appointments, medicines=medicines)

@app.route("/add_appointment", methods=["POST"])
def add_appointment():
    doctor = request.form["doctor"]
    date = request.form["date"]
    time = request.form["time"]

    conn = sqlite3.connect("database.db")
    c = conn.cursor()
    c.execute("INSERT INTO appointments (doctor, date, time) VALUES (?, ?, ?)", (doctor, date, time))
    conn.commit()
    conn.close()

    return redirect("/")

@app.route("/add_medicine", methods=["POST"])
def add_medicine():
    name = request.form["name"]
    time = request.form["time"]
    days = request.form["days"]

    conn = sqlite3.connect("database.db")
    c = conn.cursor()
    c.execute("INSERT INTO medicines (name, time, days) VALUES (?, ?, ?)", (name, time, days))
    conn.commit()
    conn.close()

    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)

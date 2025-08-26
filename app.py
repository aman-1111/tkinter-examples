from flask import Flask, request, render_template
import sqlite3  

app = Flask(__name__)

@app.route("/")
def form():
    return render_template("index.html")

@app.route("/submit", methods=["POST"])
def submit():
    name = request.form["name"]
    email = request.form["email"]

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    try:
        cursor.execute("INSERT INTO users (name, email) VALUES (?, ?)", (name, email))
        conn.commit()
        msg = "Record successfully added."
    except Exception as e:
        conn.rollback()
        msg = f"Error: {e}"
    
    conn.close()
    return msg

if __name__ == "__main__":
    app.run(debug=True)

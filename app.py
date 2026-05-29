from flask import Flask, render_template, request
import mysql.connector

app = Flask(__name__)

# MySQL Connection
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Root@1234",
    database="mood_manager"
)

cursor = db.cursor()

@app.route("/", methods=["GET", "POST"])
def home():

    task = ""

    if request.method == "POST":

        mood = request.form["mood"]

        query = "SELECT task_suggestion FROM moods WHERE mood_name=%s"
        cursor.execute(query, (mood,))

        result = cursor.fetchone()

        if result:
            task = result[0]

    return render_template("index.html", task=task)

if __name__ == "__main__":
    app.run(debug=True)
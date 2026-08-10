import json
from flask import Flask, request, render_template, redirect, url_for, jsonify
import os
from pymongo import MongoClient
from dotenv import load_dotenv


load_dotenv()
app = Flask(__name__)


MONGO_URI = os.getenv("MONGODB_URI")
client = MongoClient(MONGO_URI)
db = client["mydatabase"]
collection = db["users"]


@app.route('/health')
def health():
    return {"status": "healthy"}, 200

@app.route("/")
def hello_world():
    return render_template("signup.html")

@app.route("/api")
def api():
    file = open("data.json","r");
    data = json.load(file);
    file.close();
    return jsonify(data)

@app.route("/user")
def user():

    # curl http://127.0.0.1:5000/user <- commnad for print user data in terminal

    for user in collection.find():
        print(user)

    return "Users printed in terminal."

@app.route("/submit", methods=["POST"])
def submit():

    try:
        form_data = dict(request.form)
        collection.insert_one(form_data)
        return redirect(url_for("success"))

    except Exception as e:
        return render_template("index.html", error=str(e))


@app.route("/success")
def success():
    return render_template("success.html")


if __name__ == "__main__":
    app.run(debug=True)

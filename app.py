from flask import Flask
app = Flask(__name__)

@app.route("/")
def home():
    return "Welcome to CI/CD Project 2!"

app.run(host="0.0.0.0", port=5000)

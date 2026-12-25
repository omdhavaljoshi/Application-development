# flask/django
from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    msg = jsonify({"message":"This is a response form the server/backend we have created", 
            "status": "success"})
    return msg

app.run(debug=True)
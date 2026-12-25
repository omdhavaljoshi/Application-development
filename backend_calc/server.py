from flask import Flask,render_template,request

app = Flask(__name__)

@app.route('/',methods=["POST","GET"])
def home():
    res = 0
    if request.method == "POST":
        num1 = float(request.form['number1'])
        num2 = float(request.form['number2'])
        opperation = request.form['operation']

        if opperation == "+":
            res = num1 + num2
        if opperation == '-':
            res = num1-num2
        if opperation == "*":
            res = num1*num2
        if opperation == "/":
            try:
                res = num1/num2
            except Exception as e:
                res = "Undifined"
    return render_template("index.html",result=res)
@app.route("/about")
def aboutme():
    return render_template("about.html")

app.run(debug=True)
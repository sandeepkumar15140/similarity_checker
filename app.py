from flask import Flask
from flask import Flask, render_template, request
from similarity_checker import main

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    value1 = None
    value2 = None
    result = None
    if request.method == "POST":
        value1 = request.form.get("input1")
        value2 = request.form.get("input2")
        result = main(value1, value2)
    return render_template('index.html', v1=value1, v2=value2, result=result)

if __name__ == '__main__':
    app.run(debug=True)
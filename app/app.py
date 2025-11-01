from flask import Flask, render_template, request
from app.model_predict import predict_url

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    prediction = None
    url = ""
    if request.method == "POST":
        url = request.form.get("url")
        if url:
            prediction = predict_url(url)
    return render_template("index.html", prediction=prediction, url=url)

if __name__ == "__main__":
    app.run(debug=True)

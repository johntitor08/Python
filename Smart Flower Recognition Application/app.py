# app.py
from flask import Flask, render_template, request
import joblib
from sklearn.datasets import load_iris

app = Flask(__name__)

# Modeli yükle
model = joblib.load("iris_model.pkl")
iris = load_iris()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    try:
        # Formdan verileri al
        features = [
            float(request.form["sepal_length"]),
            float(request.form["sepal_width"]),
            float(request.form["petal_length"]),
            float(request.form["petal_width"])
        ]
        if any(value <= 0 or value > 20 for value in features):
            return "Değerler 0 ile 20 arasında olmalı.", 400

        prediction = model.predict([features])[0]
        flower = iris.target_names[prediction]

        return render_template("result.html", flower=flower, features=features)
    except (KeyError, ValueError):
        return "Hatalı giriş yaptınız.", 400

if __name__ == "__main__":
    app.run(debug=False)

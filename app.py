import pickle

import numpy as np
from flask import Flask, jsonify, render_template, request

app = Flask(__name__)

# Load the model and scaler
with open("regmodel.pkl", "rb") as file:
    regmodel = pickle.load(file)

with open("scaling.pkl", "rb") as file:
    scalar = pickle.load(file)


@app.route("/")
def home():
    return render_template("home.html")


@app.route("/predict_api", methods=["POST"])
def predict_api():
    data = request.json["data"]

    print(data)

    input_data = np.array(list(data.values())).reshape(1, -1)

    new_data = scalar.transform(input_data)

    output = regmodel.predict(new_data)

    print(output[0])

    return jsonify(float(output[0]))


@app.route("/predict", methods=["POST"])
def predict():
    data = [float(x) for x in request.form.values()]

    final_input = scalar.transform(np.array(data).reshape(1, -1))

    output = regmodel.predict(final_input)[0]
    price = output * 100000

    return render_template(
        "home.html", prediction_text=f"Predicted House Value: ${price:,.2f}"
    )


if __name__ == "__main__":
    app.run(debug=True)

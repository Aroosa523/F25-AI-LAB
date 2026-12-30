
from flask import Flask, render_template, request
import joblib
import numpy as np

app = Flask(__name__)

# Load the saved machine learning model
model = joblib.load("model.pkl")

# Iris species mapping (based on alphabetical LabelEncoder order)
species = {
    0: "Iris-setosa",
    1: "Iris-versicolor",
    2: "Iris-virginica"
}


@app.route("/", methods=["GET", "POST"])
def home():

    prediction = None
    error = None

    if request.method == "POST":
        try:
            # Get input values from the HTML form
            sepal_length = float(request.form["sepal_length"])
            sepal_width = float(request.form["sepal_width"])
            petal_length = float(request.form["petal_length"])
            petal_width = float(request.form["petal_width"])

            values = [
                sepal_length,
                sepal_width,
                petal_length,
                petal_width
            ]

            # Validate input values
            if not all(np.isfinite(values)):
                raise ValueError("Please enter valid finite numbers.")

            if any(value <= 0 for value in values):
                raise ValueError("Measurements must be greater than zero.")

            # Prepare input for prediction
            input_data = np.array([values])

            # Make prediction
            result = model.predict(input_data)[0]

            prediction = species.get(
                int(result), f"Class {result}"
            )

        except (ValueError, TypeError):
            error = "Invalid input! Please enter valid positive numbers."

        except Exception:
            error = "Prediction could not be completed. Please check the inputs."

    return render_template(
        "index.html",
        prediction=prediction,
        error=error
    )


if __name__ == "__main__":
    app.run(debug=True)

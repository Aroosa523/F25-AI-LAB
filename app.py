
from flask import Flask, request, render_template_string
import pandas as pd
import joblib

app = Flask(__name__)

# Load Saved Model
model = joblib.load("model.pkl")

# Website HTML
html = """
<!DOCTYPE html>
<html>
<head>
    <h1>🚢 Titanic Survival Predictor</h1>
<p>Machine Learning Based Passenger Survival Prediction</p>
    <style>
        body {
            font-family: Arial;
            background-color: #eaf0f6;
            text-align: center;
            padding: 30px;
        }
        .container {
            background: white;
            padding: 25px;
            width: 350px;
            margin: auto;
            border-radius: 10px;
        }
        input, select {
            width: 90%;
            padding: 10px;
            margin: 7px;
        }
        button {
            background: #1769aa;
            color: white;
            padding: 12px;
            border: none;
            cursor: pointer;
        }
        h2 { color: #1769aa; }
    </style>
</head>
<body>

<div class="container">
    <h2>Titanic Survival Prediction</h2>

    <form method="POST">

        <input type="number" name="Pclass"
        placeholder="Passenger Class (1-3)" min="1" max="3"
        required>

        <select name="Sex" required>
            <option value="">Select Gender</option>
            <option value="male">Male</option>
            <option value="female">Female</option>
        </select>

        <input type="number" name="Age"
        placeholder="Age" min="0" max="100" step="any" required>

        <input type="number" name="SibSp"
        placeholder="Siblings / Spouses" min="0" required>

        <input type="number" name="Parch"
        placeholder="Parents / Children" min="0" required>

        <input type="number" name="Fare"
        placeholder="Fare" min="0" step="any" required>

        <select name="Embarked" required>
            <option value="">Select Embarked</option>
            <option value="S">Southampton (S)</option>
            <option value="C">Cherbourg (C)</option>
            <option value="Q">Queenstown (Q)</option>
        </select>

        <button type="submit">Predict Survival</button>

    </form>

    <h3>{{ result }}</h3>
    <p>{{ error }}</p>
</div>

</body>
</html>
"""


@app.route("/", methods=["GET", "POST"])
def home():

    result = ""
    error = ""

    if request.method == "POST":

        try:
            pclass = int(request.form["Pclass"])
            sex = request.form["Sex"]
            age = float(request.form["Age"])
            sibsp = int(request.form["SibSp"])
            parch = int(request.form["Parch"])
            fare = float(request.form["Fare"])
            embarked = request.form["Embarked"]

            # Validate Input
            if pclass not in [1, 2, 3]:
                raise ValueError("Passenger class must be 1, 2 or 3.")

            if sex not in ["male", "female"]:
                raise ValueError("Invalid gender.")

            if age < 0 or age > 100:
                raise ValueError("Age must be between 0 and 100.")

            if sibsp < 0 or parch < 0 or fare < 0:
                raise ValueError("Values cannot be negative.")

            if embarked not in ["S", "C", "Q"]:
                raise ValueError("Invalid Embarked value.")

            # Prepare Passenger Data
            passenger = pd.DataFrame([{
                "Pclass": pclass,
                "Sex": sex,
                "Age": age,
                "SibSp": sibsp,
                "Parch": parch,
                "Fare": fare,
                "Embarked": embarked
            }])

            # Make Prediction
            prediction = model.predict(passenger)

            if prediction[0] == 1:
                result = "Prediction: Survived"
            else:
                result = "Prediction: Did Not Survive"

        except (ValueError, TypeError) as e:
            error = "Invalid Input: " + str(e)

        except Exception:
            error = "Please enter valid passenger details."

    return render_template_string(
        html, result=result, error=error
    )


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8000, debug=True)

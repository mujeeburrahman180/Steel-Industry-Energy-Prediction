
from flask import Flask, render_template, request
import joblib
import pandas as pd
import os

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

MODEL_PATH = os.path.join(BASE_DIR, "models", "model.joblib")

model = joblib.load(MODEL_PATH)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")


@app.route("/predict", methods=["GET", "POST"])
def predict():

    prediction = None
    error = None

    if request.method == "POST":

        try:
            input_data = {
                "Lagging_Current_Reactive.Power_kVarh": float(request.form["lagging_reactive"]),
                "Leading_Current_Reactive_Power_kVarh": float(request.form["leading_reactive"]),
                "Lagging_Current_Power_Factor": float(request.form["lagging_pf"]),
                "Leading_Current_Power_Factor": float(request.form["leading_pf"]),
                "NSM": int(request.form["nsm"]),
                "WeekStatus": request.form["week_status"],
                "Day_of_week": request.form["day_of_week"],
                "Load_Type": request.form["load_type"],
                "Hour": int(request.form["hour"]),
                "Day": int(request.form["day"]),
                "Month": int(request.form["month"]),
                "Is_Weekend": int(request.form["is_weekend"]),
                "Power Factor Ratio": float(request.form["power_ratio"])
            }

            input_df = pd.DataFrame([input_data])

            prediction = round(float(model.predict(input_df)[0]), 4)

        except Exception as e:
            error = str(e)

    return render_template(
        "predict.html",
        prediction=prediction,
        error=error
    )


if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=False,
        use_reloader=False
    )

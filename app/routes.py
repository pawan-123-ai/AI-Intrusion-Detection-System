from flask import render_template, request
from app import app
from model.predict import predict
from database.db import predictions_collection



@app.route("/", methods=["GET", "POST"])
def home():

    prediction = None

    if request.method == "POST":

        duration = float(request.form["duration"])
        src_bytes = float(request.form["src_bytes"])
        dst_bytes = float(request.form["dst_bytes"])

        sample_input = [0] * 41

        sample_input[0] = duration
        sample_input[4] = src_bytes
        sample_input[5] = dst_bytes

        prediction = predict(sample_input)

        predictions_collection.insert_one({

            "duration": duration,
            "src_bytes": src_bytes,
            "dst_bytes": dst_bytes,
            "prediction": prediction

        })

    logs = list(
        predictions_collection.find().sort("_id", -1).limit(10)
    )

    attack_data = predictions_collection.aggregate([

        {
            "$group": {
                "_id": "$prediction",
                "count": {"$sum": 1}
            }
        }

    ])

    chart_labels = []
    chart_values = []

    for item in attack_data:

        chart_labels.append(item["_id"])
        chart_values.append(item["count"])
        

    return render_template(

        "index.html",

        prediction=prediction,
        logs=logs,

        chart_labels=chart_labels,
        chart_values=chart_values

    )
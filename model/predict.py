import joblib
import numpy as np

model = joblib.load("model/model.pkl")

attack_labels = {
    0: "Normal Traffic",
    1: "DoS Attack",
    2: "Probe Attack",
    3: "R2L Attack",
    4: "U2R Attack",
    5: "Neptune Attack",
    6: "Smurf Attack",
    7: "Back Attack",
    8: "Teardrop Attack",
    9: "Satan Attack",
    10: "Ipsweep Attack",
    11: "Portsweep Attack"
}

def predict(data):

    data = np.array(data).reshape(1, -1)

    prediction = model.predict(data)[0]

    return attack_labels.get(prediction, f"Unknown Attack ({prediction})")
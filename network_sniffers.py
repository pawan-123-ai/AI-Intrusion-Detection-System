from scapy.all import sniff
from feature_extractor import extract_features
from model.predict import predict
from app import socketio
from database.db import predictions_collection
from datetime import datetime


def process_packet(packet):

    print("\nPacket Captured!")

    features = extract_features(packet)

    prediction = predict(features)

    print("Prediction:", prediction)

    log = {

        "prediction": prediction,

        "duration": features[0],

        "src_bytes": features[4],
-+
-+
        "dst_bytes": features[5],

        "timestamp": datetime.now().strftime("%H:%M:%S")

    }

    predictions_collection.insert_one(log)

    socketio.emit("new_attack", log)


print("AI Network Sniffing Started...")

sniff(prn=process_packet, store=False)
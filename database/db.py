from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")

db = client["ai_intrusion_db"]

predictions_collection = db["predictions"]
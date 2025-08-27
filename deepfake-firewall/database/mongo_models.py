# MongoDB models for logging metadata
from pymongo import MongoClient

client = MongoClient('mongodb://localhost:27017/')
db = client['deepfake_firewall']

# Example model
metadata = db['metadata']

def log_metadata(filename, verdict, confidence):
    metadata.insert_one({
        'filename': filename,
        'verdict': verdict,
        'confidence': confidence
    })

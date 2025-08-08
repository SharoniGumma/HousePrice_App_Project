from pymongo import MongoClient

# MongoDB Configuration
client = MongoClient("mongodb://localhost:27017/")
db = client["house_price_db"]
collection = db["house_data"]

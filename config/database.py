from pymongo import MongoClient

MONGO_URL = "mongodb+srv://saloni:saloni12345@cluster0.itoizst.mongodb.net/?retryWrites=true&w=majority"

client = MongoClient(MONGO_URL)

db = client["insurance"]

prediction_collection = db["predictions"]
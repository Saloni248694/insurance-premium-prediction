import os
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

MONGO_URL = os.getenv("mongodb+srv://saloni:saloni12345@cluster0.itoizst.mongodb.net/?retryWrites=true&w=majority")

client = MongoClient(MONGO_URL)

db = client["insurance"]

prediction_collection = db["predictions"]




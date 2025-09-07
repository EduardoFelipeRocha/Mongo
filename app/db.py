import os
from pymongo import MongoClient
from pymongo.collection import Collection

MONGO_URI = os.getenv("MONGO_URI", "mongodb://192.168.1.100:27017/")
DB_NAME = "userdb"
USER_COLLECTION = "users"

client = MongoClient(MONGO_URI)
db = client[DB_NAME]

def get_user_collection() -> Collection:
    return db[USER_COLLECTION]

def close_mongo_connection():
    client.close()

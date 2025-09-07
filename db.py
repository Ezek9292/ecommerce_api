from pymongo import MongoClient
import os
from dotenv import load_dotenv

load_dotenv()

# connect to mongo Atlas Cluster
mongo_client = MongoClient(os.getenv("MONGO_URI"))

# Access database
products_db = mongo_client["event_manager_db"]

# Pick a collection to operate on
product_catlogue = products_db["events"]

import mongoengine as me
import os
from dotenv import load_dotenv
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

MONGO_URI = os.getenv("MONGO_URI")

# If MONGO_URI is not set, use default localhost connection
# For production, set MONGO_URI in environment variables or .env file
if MONGO_URI:
    me.connect(host=MONGO_URI)
else:
    # Default to local MongoDB instance
    # Make sure MongoDB is running on localhost:27017
    try:
        me.connect(host='mongodb://localhost:27017/', db='trip_planner')
    except Exception as e:
        print(f"Warning: Could not connect to MongoDB. Error: {e}")
        print("Please ensure MongoDB is running or set MONGO_URI environment variable.")
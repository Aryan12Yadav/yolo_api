import os
from dotenv import load_dotenv
from pymongo import MongoClient

load_dotenv()

class Settings:
    # Core
    MODEL_PATH: str = os.getenv("MODEL_PATH", "weights/best.pt")

    # Mongo
    MONGO_URI: str = os.getenv("MONGO_URI", "mongodb://localhost:27017")
    DB_NAME: str = os.getenv("DB_NAME", "floorplan_db")

    # AWS S3 (later use)
    # AWS_ACCESS_KEY: str = os.getenv("AWS_ACCESS_KEY", "")
    # AWS_SECRET_KEY: str = os.getenv("AWS_SECRET_KEY", "")
    # AWS_BUCKET_NAME: str = os.getenv("AWS_BUCKET_NAME", "")
    # AWS_REGION: str = os.getenv("AWS_REGION", "ap-south-1")


# Initialize settings
settings = Settings()

# -------- MongoDB Connection --------
client = MongoClient(settings.MONGO_URI)
db = client[settings.DB_NAME]

# Collection
predictions_collection = db["predictions"]
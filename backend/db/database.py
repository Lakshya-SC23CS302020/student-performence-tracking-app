import os
from motor.motor_asyncio import AsyncIOMotorClient
from dotenv import load_dotenv
import logging

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017")
DATABASE_NAME = os.getenv("DATABASE_NAME", "student_db")
COLLECTION_NAME = os.getenv("COLLECTION_NAME", "students")

class Database:
    client: AsyncIOMotorClient = None

db = Database()

async def connect_to_mongo():
    try:
        logging.info(f"Connecting to MongoDB at {MONGO_URI}...")
        db.client = AsyncIOMotorClient(
            MONGO_URI,
            serverSelectionTimeoutMS=1000,
            connectTimeoutMS=1000,
            socketTimeoutMS=2000,
        )
        logging.info("Connected to MongoDB successfully!")
    except Exception as e:
        logging.error(f"Failed to connect to MongoDB: {e}")
        raise e

async def close_mongo_connection():
    if db.client:
        logging.info("Closing MongoDB connection...")
        db.client.close()
        logging.info("MongoDB connection closed.")

def get_database():
    return db.client[DATABASE_NAME]

def get_student_collection():
    database = get_database()
    return database[COLLECTION_NAME]

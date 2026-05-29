from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes import students, analytics
from db.database import connect_to_mongo, close_mongo_connection
from db import demo_data
from db.database import db
import os

app = FastAPI(title="Student Performance Tracking System API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
async def startup_db_client():
    await connect_to_mongo()
    try:
        if db.client is None:
            return
        database = db.client[os.getenv("DATABASE_NAME", "student_db")]
        collection = database[os.getenv("COLLECTION_NAME", "students")]
        count = await collection.count_documents({})
        if count == 0:
            students_data = demo_data.list_students()
            if students_data:
                await collection.insert_many(students_data)
    except Exception:
        # Keep app booting even if Mongo is unavailable.
        pass

@app.on_event("shutdown")
async def shutdown_db_client():
    await close_mongo_connection()

app.include_router(students.router, prefix="/api/students", tags=["Students"])
app.include_router(analytics.router, prefix="/api/analytics", tags=["Analytics"])

@app.get("/")
def root():
    return {"message": "Welcome to Student Performance Tracking System API"}

from fastapi import APIRouter, HTTPException, status
from typing import List
from models.student import StudentCreate, StudentUpdate
from services.calculator import compute_student_metrics
from db.database import db
from db import demo_data
import os

router = APIRouter()

def get_collection():
    if db.client is None:
        return None
    return db.client[os.getenv("DATABASE_NAME", "student_db")][os.getenv("COLLECTION_NAME", "students")]


def _use_demo_fallback() -> bool:
    return get_collection() is None

@router.get("/", response_model=List[dict])
async def get_all_students():
    collection = get_collection()
    if _use_demo_fallback():
        return demo_data.list_students()
    try:
        students = await collection.find({}, {"_id": 0}).to_list(1000)
        if not students:
            return demo_data.list_students()
        return students
    except Exception:
        return demo_data.list_students()

@router.get("/{roll_no}", response_model=dict)
async def get_student(roll_no: str):
    collection = get_collection()
    if _use_demo_fallback():
        student = demo_data.get_student_by_roll(roll_no)
        if not student:
            raise HTTPException(status_code=404, detail="Student not found")
        return student

    try:
        student = await collection.find_one({"roll_no": roll_no}, {"_id": 0})
    except Exception:
        student = demo_data.get_student_by_roll(roll_no)

    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    return student

@router.post("/", response_model=dict, status_code=status.HTTP_201_CREATED)
async def create_student(student: StudentCreate):
    collection = get_collection()

    student_dict = student.dict(by_alias=True)
    student_data = compute_student_metrics(student_dict)

    if _use_demo_fallback():
        try:
            return demo_data.create_student(student_data)
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc))

    try:
        existing = await collection.find_one({"roll_no": student.roll_no})
        if existing:
            raise HTTPException(status_code=400, detail="Student with this roll number already exists")
        await collection.insert_one(student_data)
    except HTTPException:
        raise
    except Exception:
        try:
            return demo_data.create_student(student_data)
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc))

    student_data.pop("_id", None)
    return student_data

@router.put("/{roll_no}", response_model=dict)
async def update_student(roll_no: str, student: StudentUpdate):
    collection = get_collection()

    student_dict = student.dict(by_alias=True)
    student_data = compute_student_metrics(student_dict)

    if _use_demo_fallback():
        updated = demo_data.update_student(roll_no, student_data)
        if not updated:
            raise HTTPException(status_code=404, detail="Student not found")
        return updated

    try:
        existing = await collection.find_one({"roll_no": roll_no})
        if not existing:
            raise HTTPException(status_code=404, detail="Student not found")

        await collection.update_one({"roll_no": roll_no}, {"$set": student_data})
        updated_student = await collection.find_one({"roll_no": roll_no}, {"_id": 0})
        return updated_student
    except HTTPException:
        raise
    except Exception:
        updated = demo_data.update_student(roll_no, student_data)
        if not updated:
            raise HTTPException(status_code=404, detail="Student not found")
        return updated

@router.delete("/{roll_no}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_student(roll_no: str):
    collection = get_collection()

    if _use_demo_fallback():
        deleted = demo_data.delete_student(roll_no)
        if not deleted:
            raise HTTPException(status_code=404, detail="Student not found")
        return {"message": "deleted"}

    try:
        result = await collection.delete_one({"roll_no": roll_no})
        if result.deleted_count == 0:
            raise HTTPException(status_code=404, detail="Student not found")
    except HTTPException:
        raise
    except Exception:
        deleted = demo_data.delete_student(roll_no)
        if not deleted:
            raise HTTPException(status_code=404, detail="Student not found")

    return {"message": "deleted"}

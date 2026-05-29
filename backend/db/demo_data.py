from __future__ import annotations

from pathlib import Path
from typing import Dict, List, Optional

import openpyxl

from services.calculator import compute_student_metrics


SUBJECT_KEYS = [
    "physics",
    "chemistry",
    "maths",
    "biology",
    "accountancy",
    "business_studies",
    "economics",
    "history",
    "political_science",
    "geography",
    "sociology",
    "english",
]


_demo_students_cache: Optional[List[dict]] = None


def _dataset_path() -> Path:
    # Dataset file is at workspace root beside frontend/backend folders.
    return Path(__file__).resolve().parents[2] / "student_dataset_final.xlsx"


def _to_float(value) -> Optional[float]:
    if value is None or value == "":
        return None
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def _to_int_or_float(value):
    if value is None or value == "":
        return None
    try:
        number = float(value)
    except (TypeError, ValueError):
        return None
    return int(number) if number.is_integer() else number


def _row_to_student(row_map: dict) -> dict:
    student = {
        "student_name": str(row_map.get("student_name", "")).strip(),
        "roll_no": str(row_map.get("roll_no", "")).strip(),
        "class": str(row_map.get("class", "")).strip(),
        "stream": str(row_map.get("stream", "General")).strip() or "General",
        "board": str(row_map.get("board", "CBSE")).strip() or "CBSE",
        "gender": str(row_map.get("gender", "Other")).strip() or "Other",
        "study_hours_per_day": _to_float(row_map.get("study_hours_per_day")) or 0.0,
        "attendance_percentage": _to_float(row_map.get("attendance_percentage")) or 0.0,
        "fa1_marks": _to_float(row_map.get("fa1_marks")) or 0.0,
        "midterm_marks": _to_float(row_map.get("midterm_marks")) or 0.0,
        "preboard_marks": _to_float(row_map.get("preboard_marks")) or 0.0,
        "previous_class_marks": _to_float(row_map.get("previous_class_marks")) or 0.0,
        "subjects": {
            subject: _to_int_or_float(row_map.get(subject)) for subject in SUBJECT_KEYS
        },
    }
    return compute_student_metrics(student)


def load_demo_students(force_reload: bool = False) -> List[dict]:
    global _demo_students_cache

    if _demo_students_cache is not None and not force_reload:
        return _demo_students_cache

    path = _dataset_path()
    if not path.exists():
        _demo_students_cache = []
        return _demo_students_cache

    workbook = openpyxl.load_workbook(path, read_only=True)
    sheet = workbook.active

    header = [str(value).strip() if value is not None else "" for value in next(sheet.iter_rows(min_row=1, max_row=1, values_only=True))]

    students: List[dict] = []
    for row in sheet.iter_rows(min_row=2, values_only=True):
        row_map = {header[idx]: row[idx] for idx in range(min(len(header), len(row)))}
        student = _row_to_student(row_map)
        if student["roll_no"]:
            students.append(student)

    _demo_students_cache = students
    return _demo_students_cache


def list_students() -> List[dict]:
    return list(load_demo_students())


def get_student_by_roll(roll_no: str) -> Optional[dict]:
    for student in load_demo_students():
        if student.get("roll_no") == roll_no:
            return student
    return None


def create_student(student_data: dict) -> dict:
    students = load_demo_students()
    if any(s.get("roll_no") == student_data.get("roll_no") for s in students):
        raise ValueError("Student with this roll number already exists")
    students.append(student_data)
    return student_data


def update_student(roll_no: str, student_data: dict) -> Optional[dict]:
    students = load_demo_students()
    for idx, student in enumerate(students):
        if student.get("roll_no") == roll_no:
            students[idx] = student_data
            return student_data
    return None


def delete_student(roll_no: str) -> bool:
    students = load_demo_students()
    for idx, student in enumerate(students):
        if student.get("roll_no") == roll_no:
            students.pop(idx)
            return True
    return False
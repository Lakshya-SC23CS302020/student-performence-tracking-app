from fastapi import APIRouter
from db.database import db
from db import demo_data
import os

router = APIRouter()

def get_collection():
    if db.client is None:
        return None
    return db.client[os.getenv("DATABASE_NAME", "student_db")][os.getenv("COLLECTION_NAME", "students")]


def _risk_distribution(students: list[dict]) -> dict:
    distribution = {"Low": 0, "Medium": 0, "High": 0}
    for student in students:
        level = student.get("risk_level")
        if level in distribution:
            distribution[level] += 1
    return distribution


def _build_dashboard_from_students(students: list[dict]) -> dict:
    total_students = len(students)
    if total_students == 0:
        return {
            "total_students": 0,
            "average_overall_percentage": 0.0,
            "average_predicted_percentage": 0.0,
            "at_risk_students": 0,
            "risk_distribution": {"Low": 0, "Medium": 0, "High": 0},
            "top_performers": [],
        }

    avg_overall = round(
        sum(student.get("overall_percentage", 0) for student in students) / total_students, 2
    )
    avg_predicted = round(
        sum(student.get("predicted_board_percentage", 0) for student in students) / total_students,
        2,
    )
    risk_distribution = _risk_distribution(students)
    top_performers = sorted(
        students,
        key=lambda student: student.get("overall_percentage", 0),
        reverse=True,
    )[:5]

    return {
        "total_students": total_students,
        "average_overall_percentage": avg_overall,
        "average_predicted_percentage": avg_predicted,
        "at_risk_students": risk_distribution["High"],
        "risk_distribution": risk_distribution,
        "top_performers": [
            {
                "student_name": student.get("student_name"),
                "roll_no": student.get("roll_no"),
                "overall_percentage": student.get("overall_percentage", 0),
                "class": student.get("class"),
                "stream": student.get("stream"),
            }
            for student in top_performers
        ],
    }


def _build_performance_from_students(students: list[dict]) -> dict:
    if not students:
        return {
            "stream_performance": [],
            "stream_comparison": [],
            "exam_trends": [],
            "subject_performance": [],
            "attendance_vs_performance": [],
            "marks_distribution": [],
        }

    stream_totals = {}
    for student in students:
        stream = student.get("stream", "General")
        if stream not in stream_totals:
            stream_totals[stream] = {"sum": 0.0, "count": 0}
        stream_totals[stream]["sum"] += float(student.get("overall_percentage", 0) or 0)
        stream_totals[stream]["count"] += 1

    stream_performance = [
        {
            "_id": stream,
            "avg_overall": round(values["sum"] / values["count"], 2),
        }
        for stream, values in stream_totals.items()
        if values["count"] > 0
    ]

    exam_fields = [
        ("FA1", "fa1_marks"),
        ("Midterm", "midterm_marks"),
        ("Preboard", "preboard_marks"),
        ("Predicted", "predicted_board_percentage"),
    ]
    exam_trends = []
    for exam_name, key in exam_fields:
        values = [float(student.get(key, 0) or 0) for student in students]
        average_marks = round(sum(values) / len(values), 2) if values else 0.0
        exam_trends.append({"exam": exam_name, "average_marks": average_marks})

    stream_comparison = []
    for stream, values in stream_totals.items():
        stream_students = [student for student in students if student.get("stream", "General") == stream]
        avg_predicted = 0.0
        if stream_students:
            avg_predicted = round(
                sum(float(student.get("predicted_board_percentage", 0) or 0) for student in stream_students)
                / len(stream_students),
                2,
            )
        stream_comparison.append(
            {
                "stream": stream,
                "student_count": values["count"],
                "avg_overall": round(values["sum"] / values["count"], 2),
                "avg_predicted": avg_predicted,
            }
        )

    subject_fields = [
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
    subject_performance = []
    for subject in subject_fields:
        subject_scores = []
        for student in students:
            subjects = student.get("subjects", {}) or {}
            value = subjects.get(subject)
            if value is not None:
                subject_scores.append(float(value))
        if subject_scores:
            subject_performance.append(
                {
                    "subject": subject,
                    "average": round(sum(subject_scores) / len(subject_scores), 2),
                }
            )

    attendance_vs_performance = [
        {
            "roll_no": student.get("roll_no"),
            "student_name": student.get("student_name"),
            "attendance": float(student.get("attendance_percentage", 0) or 0),
            "overall": float(student.get("overall_percentage", 0) or 0),
            "risk_level": student.get("risk_level", "Low"),
        }
        for student in students
    ]

    bins = [
        {"label": "0-49", "min": 0, "max": 49},
        {"label": "50-59", "min": 50, "max": 59},
        {"label": "60-69", "min": 60, "max": 69},
        {"label": "70-79", "min": 70, "max": 79},
        {"label": "80-89", "min": 80, "max": 89},
        {"label": "90-100", "min": 90, "max": 100},
    ]
    marks_distribution = []
    for bin_item in bins:
        count = 0
        for student in students:
            value = float(student.get("overall_percentage", 0) or 0)
            if bin_item["min"] <= value <= bin_item["max"]:
                count += 1
        marks_distribution.append({"range": bin_item["label"], "count": count})

    return {
        "stream_performance": stream_performance,
        "stream_comparison": stream_comparison,
        "exam_trends": exam_trends,
        "subject_performance": subject_performance,
        "attendance_vs_performance": attendance_vs_performance,
        "marks_distribution": marks_distribution,
    }

@router.get("/dashboard")
async def get_dashboard_stats():
    collection = get_collection()
    if collection is None:
        return _build_dashboard_from_students(demo_data.list_students())
    try:
        students = await collection.find({}, {"_id": 0}).to_list(2000)
        if not students:
            return _build_dashboard_from_students(demo_data.list_students())
        return _build_dashboard_from_students(students)
    except Exception:
        return _build_dashboard_from_students(demo_data.list_students())

@router.get("/performance")
async def get_performance_trends():
    collection = get_collection()
    if collection is None:
        return _build_performance_from_students(demo_data.list_students())
    try:
        students = await collection.find({}, {"_id": 0}).to_list(2000)
        if not students:
            return _build_performance_from_students(demo_data.list_students())
        return _build_performance_from_students(students)
    except Exception:
        return _build_performance_from_students(demo_data.list_students())

@router.get("/risk")
async def get_at_risk_students():
    collection = get_collection()
    if collection is None:
        return [
            student
            for student in demo_data.list_students()
            if student.get("risk_level") == "High"
        ]
    try:
        return await collection.find({"risk_level": "High"}, {"_id": 0}).to_list(200)
    except Exception:
        return [
            student
            for student in demo_data.list_students()
            if student.get("risk_level") == "High"
        ]

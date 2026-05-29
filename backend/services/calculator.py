def calculate_overall_percentage(subjects: dict) -> float:
    """Average of available subject scores"""
    scores = [score for subject, score in subjects.items() if score is not None]
    if not scores:
        return 0.0
    return sum(scores) / len(scores)

def calculate_predicted_board_percentage(fa1: float, midterm: float, preboard: float, overall: float) -> float:
    """(predicted = (fa1 + midterm + preboard + overall) / 4)"""
    return (fa1 + midterm + preboard + overall) / 4.0

def calculate_risk_level(attendance: float, predicted: float) -> str:
    """
    IF attendance < 70 OR predicted < 60 -> High
    ELSE IF predicted < 75 -> Medium
    ELSE -> Low
    """
    if attendance < 70.0 or predicted < 60.0:
        return "High"
    elif predicted < 75.0:
        return "Medium"
    else:
        return "Low"

def compute_student_metrics(student_data: dict) -> dict:
    subjects = student_data.get("subjects", {})
    if isinstance(subjects, object) and not isinstance(subjects, dict): # if pydantic model
        subjects = subjects.dict()

    overall = calculate_overall_percentage(subjects)
    predicted = calculate_predicted_board_percentage(
        student_data.get("fa1_marks", 0),
        student_data.get("midterm_marks", 0),
        student_data.get("preboard_marks", 0),
        overall
    )
    risk = calculate_risk_level(student_data.get("attendance_percentage", 0), predicted)
    
    student_data["overall_percentage"] = round(overall, 2)
    student_data["predicted_board_percentage"] = round(predicted, 2)
    student_data["risk_level"] = risk
    
    return student_data

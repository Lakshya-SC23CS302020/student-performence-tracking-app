# STUDENT PERFORMANCE TRACKING SYSTEM

## A Minor Project Report
Submitted in partial fulfillment of requirement of the Degree of Bachelor of Technology in Computer Science & Engineering

Prepared By: <Student Name(s)>  
University Roll No(s): <Roll No(s)>  
Guided By: <Guide Name(s)>  
Department of Computer Science & Engineering  
Faculty of Engineering  
Medi-Caps University, Indore  
Month-Year: April 2026

---

## Report Approval
The project work titled Student Performance Tracking System is approved as a creditable study in partial fulfillment of the degree requirements.

Internal Examiner: ____________________  
External Examiner: ____________________

---

## Declaration
This report titled Student Performance Tracking System is an authentic work carried out under the guidance of the faculty supervisor and has not been submitted elsewhere for any degree/diploma.

Student Signature(s): ____________________

---

## Certificate
This is to certify that the project work titled Student Performance Tracking System has been carried out by the student(s) under my guidance and supervision.

Guide Signature: ____________________  
HOD Signature: ____________________

---

## Acknowledgement
The team expresses sincere gratitude to the department faculty, project guide, and institution for their continuous support and resources for completion of this project.

---

## Abstract
Student Performance Tracking System is a full-stack web application for monitoring student academic data, predicting board-level performance, identifying at-risk students, and visualizing analytics. The system provides CRUD operations for student records, calculation of derived performance metrics, and chart-based insights for streams, exams, subjects, and attendance vs performance.

The backend is built with FastAPI and MongoDB (Motor), with a robust fallback mechanism that serves demo data from an Excel dataset when database connectivity is unavailable. The frontend is built using Next.js with TypeScript, using a responsive dashboard and analytics UI.

### Keywords
Student analytics, performance prediction, FastAPI, Next.js, MongoDB, risk classification, educational data

---

## Table of Contents
1. Introduction  
2. Requirements Specification  
3. Design  
4. Implementation, Testing, and Maintenance  
5. Results and Discussion  
6. Summary and Conclusions  
7. Future Scope  
Appendix  
Bibliography

---

## List of Figures
1. System Architecture Diagram  
2. Use Case Diagram  
3. ER Diagram  
4. Data Flow Diagram  
5. Control Flow Diagram  
6. State Transition Diagram  
7. Activity Diagram  
8. Sequence Diagram  
9. Class Diagram  
10. Component Diagram  
11. Deployment Diagram  
12. Flowchart

---

## List of Tables
1. Use Case Specification - View Dashboard  
2. Data Dictionary

---

## Abbreviations
API - Application Programming Interface  
DFD - Data Flow Diagram  
ER - Entity Relationship  
UI - User Interface  
CRUD - Create, Read, Update, Delete  
IDE - Integrated Development Environment

---

## Notations & Symbols
-> Data/control flow direction  
[] Process block  
() External actor/entity  
{} Data/object representation

---

# Chapter 1: Introduction

## 1.1 Introduction
The Student Performance Tracking System is designed to maintain academic records and analyze student performance trends. It centralizes marks, attendance, study behavior, and subject-wise performance while automatically deriving overall percentage, predicted board percentage, and risk level.

## 1.2 Literature Review
Educational performance systems commonly focus on raw reporting. This project extends beyond reporting by integrating analytics and risk classification logic using academic and attendance features.

## 1.3 Objectives
- Maintain student academic records through a web interface.
- Compute derived metrics automatically.
- Classify students into Low/Medium/High risk categories.
- Provide visual analytics for decision-making.
- Support graceful fallback when MongoDB is unavailable.

## 1.4 Significance
The platform helps faculty and coordinators identify weak students early and monitor patterns by stream, subject, and attendance.

## 1.5 Research Design
A practical design-and-implementation approach was adopted:
- Data model design for student profile and marks.
- Backend API design for students and analytics.
- Frontend integration and chart-driven analytics views.
- Validation and fallback testing.

## 1.6 Source of Data
Primary source:
- Excel dataset: student_dataset_final.xlsx

Secondary source:
- User-entered student records via UI forms.

## 1.7 Chapter Scheme
- Chapter 1: Introduction and project context.
- Chapter 2: Requirements specification.
- Chapter 3: Software design and diagrams.
- Chapter 4: Implementation/testing/maintenance.
- Chapter 5: Results and UI/backend representation.
- Chapter 6: Summary and conclusions.
- Chapter 7: Future enhancements.

---

# Chapter 2: Requirements Specification

## 2.1 User Characteristics
Primary users:
- Academic staff/faculty: monitor student records and risk levels.
- Department coordinator/admin: manage records and analytics.

User expectations:
- Easy navigation, clear filtering, quick analytics response.

## 2.2 Functional Requirements
- Add, update, delete, and view student records.
- Search/filter/sort by class, stream, risk, attendance.
- Calculate metrics:
  - overall_percentage
  - predicted_board_percentage
  - risk_level
- Dashboard statistics:
  - total students
  - average overall and predicted percentages
  - risk distribution
  - top performers
- Performance analytics:
  - stream comparison
  - exam trend
  - subject performance
  - attendance vs performance
  - marks distribution
- Fallback to demo dataset when DB is unavailable.

## 2.3 Dependencies
- Python FastAPI stack
- MongoDB with Motor client
- openpyxl for Excel dataset loading
- Next.js + React + TypeScript
- Recharts for visualization

## 2.4 Performance Requirements
- API responses should be near real-time for classroom-scale records.
- Aggregation endpoints should handle up to ~2000 records in current implementation.

## 2.5 Hardware Requirements
- Development machine with Python and Node.js support.
- Optional local MongoDB server.

## 2.6 Constraints & Assumptions
- Board fixed to CBSE in model.
- Class values constrained to 10 or 12.
- Stream constrained to PCM/PCB/Commerce/Arts/General.
- If DB is unavailable, in-memory demo fallback is used.

---

# Chapter 3: Design

## 3.1 Algorithm
### 3.1.1 Performance Calculation
Overall percentage:

$$
\text{overall\_percentage} = \frac{\sum \text{available subject marks}}{\text{count of available subjects}}
$$

Predicted board percentage:

$$
\text{predicted\_board\_percentage} = \frac{\text{FA1} + \text{Midterm} + \text{Preboard} + \text{overall\_percentage}}{4}
$$

Risk classification:
- High: attendance < 70 OR predicted < 60
- Medium: predicted < 75 (and not High)
- Low: otherwise

## 3.2 Function Oriented Design (Procedural Logic)
The system applies procedural service functions in backend modules:
- Metric calculation service
- Analytics aggregation service
- CRUD handlers
- Fallback strategy handlers

## 3.3 System Design

### 3.3.1 Data Flow Diagram (Level 0/1)
```mermaid
flowchart LR
    U[Faculty/Admin User] --> F[Frontend Next.js]
    F --> A[FastAPI Backend]
    A --> M[(MongoDB)]
    A --> X[(Excel Demo Dataset)]
    A --> C[Calculation Service]
    A --> G[Analytics Aggregator]
    G --> F
    C --> A
```

### 3.3.2 Activity Diagram
```mermaid
flowchart TD
    S([Start]) --> I[Open Dashboard/Students]
    I --> R{Action?}
    R -->|View Students| VS[Fetch Student List]
    R -->|Add/Update Student| CU[Validate Input]
    R -->|View Analytics| VA[Fetch Analytics]
    CU --> CM[Compute Metrics]
    CM --> DB[(Store in DB or Demo Fallback)]
    VS --> E([Display Results])
    DB --> E
    VA --> E
    E --> N([End])
```

### 3.3.3 Flow Chart
```mermaid
flowchart TD
    A([Request Received]) --> B{Mongo Available?}
    B -->|Yes| C[Perform DB Operation]
    B -->|No| D[Use Demo Data]
    C --> E{Success?}
    E -->|Yes| F[Return API Response]
    E -->|No| D
    D --> F
    F --> G([Client Render])
```

### 3.3.4 Class Diagram
```mermaid
classDiagram
    class Subjects {
      +physics: float?
      +chemistry: float?
      +maths: float?
      +biology: float?
      +accountancy: float?
      +business_studies: float?
      +economics: float?
      +history: float?
      +political_science: float?
      +geography: float?
      +sociology: float?
      +english: float?
    }

    class StudentBase {
      +student_name: str
      +roll_no: str
      +class: 10|12
      +stream: PCM|PCB|Commerce|Arts|General
      +board: CBSE
      +gender: Male|Female|Other
      +study_hours_per_day: float
      +attendance_percentage: float
      +fa1_marks: float
      +midterm_marks: float
      +preboard_marks: float
      +previous_class_marks: float
      +subjects: Subjects
    }

    class StudentInDB {
      +overall_percentage: float
      +predicted_board_percentage: float
      +risk_level: Low|Medium|High
    }

    StudentBase --> Subjects
    StudentInDB --|> StudentBase
```

### 3.3.5 ER Diagram
```mermaid
erDiagram
    STUDENT ||--|| SUBJECT_SCORES : has

    STUDENT {
        string roll_no PK
        string student_name
        string class
        string stream
        string board
        string gender
        float study_hours_per_day
        float attendance_percentage
        float fa1_marks
        float midterm_marks
        float preboard_marks
        float previous_class_marks
        float overall_percentage
        float predicted_board_percentage
        string risk_level
    }

    SUBJECT_SCORES {
        string roll_no FK
        float physics
        float chemistry
        float maths
        float biology
        float accountancy
        float business_studies
        float economics
        float history
        float political_science
        float geography
        float sociology
        float english
    }
```

### 3.3.6 Sequence Diagram
```mermaid
sequenceDiagram
    actor User
    participant UI as Next.js UI
    participant API as FastAPI
    participant DB as MongoDB
    participant DEMO as Demo Dataset
    participant CALC as Calculator Service

    User->>UI: Submit Student Form
    UI->>API: POST /api/students
    API->>CALC: compute_student_metrics(data)
    API->>DB: insert_one(data)
    alt DB failure/unavailable
        API->>DEMO: create_student(data)
    end
    API-->>UI: Created Student JSON
    UI-->>User: Show success and refreshed list
```

## 3.4 Database Design

### 3.4.1 Logical Database Design
Main collection: students  
Primary key: roll_no  
Embedded object: subjects

### 3.4.2 Physical Database Design
MongoDB document model (JSON/BSON) is used for flexible subject field storage and simplified API retrieval.

## 3.5 Additional UML/Design (from SDS template)

### 3.5.1 Use Case Diagram
```mermaid
flowchart LR
    A[Faculty/Admin] --> UC1((View Dashboard))
    A --> UC2((Manage Students))
    A --> UC3((View Student Profile))
    A --> UC4((View Analytics))
    A --> UC5((Delete Student))

    UC2 --> UC21((Add Student))
    UC2 --> UC22((Update Student))
    UC2 --> UC23((Filter/Search Students))
```

### 3.5.2 Control Flow Diagram
```mermaid
flowchart TD
    S([Start]) --> R[Receive Request]
    R --> T{Route Type}
    T -->|Students CRUD| C1[Students Controller]
    T -->|Analytics| C2[Analytics Controller]
    C1 --> D{DB Available}
    C2 --> D
    D -->|Yes| M[Mongo Query]
    D -->|No| F[Demo Fallback]
    M --> O[Build Response]
    F --> O
    O --> E([End])
```

### 3.5.3 State Transition Diagram (Student Risk State)
```mermaid
stateDiagram-v2
    [*] --> Low
    Low --> Medium: predicted < 75
    Medium --> Low: predicted >= 75
    Medium --> High: predicted < 60 or attendance < 70
    Low --> High: predicted < 60 or attendance < 70
    High --> Medium: predicted >= 60 and attendance >= 70 and predicted < 75
    High --> Low: predicted >= 75 and attendance >= 70
```

### 3.5.4 System Architecture Diagram
```mermaid
flowchart TB
    subgraph Client
      UI[Next.js Frontend]
    end

    subgraph Server
      API[FastAPI Application]
      ST[Students Routes]
      AN[Analytics Routes]
      SV[Calculator Service]
      DD[Demo Data Service]
    end

    subgraph Data
      MDB[(MongoDB students collection)]
      XLS[(student_dataset_final.xlsx)]
    end

    UI --> API
    API --> ST
    API --> AN
    ST --> SV
    ST --> MDB
    ST --> DD
    AN --> MDB
    AN --> DD
    DD --> XLS
```

### 3.5.5 Component Diagram
```mermaid
flowchart LR
    C1[Frontend App Component] --> C2[Students Page]
    C1 --> C3[Analytics Page]
    C1 --> C4[Student Profile Page]
    C2 --> C5[API Service Module]
    C3 --> C5
    C4 --> C5
    C5 --> C6[FastAPI Students Router]
    C5 --> C7[FastAPI Analytics Router]
    C6 --> C8[Calculator]
    C6 --> C9[Database Layer]
    C7 --> C9
    C9 --> C10[(MongoDB)]
    C9 --> C11[Demo Data Loader]
```

### 3.5.6 Deployment Diagram
```mermaid
flowchart LR
    U[User Browser] --> FE[Next.js Server/Static Frontend]
    FE --> BE[FastAPI Uvicorn Server]
    BE --> DB[(MongoDB Instance)]
    BE --> XL[(Excel Dataset File)]
```

---

## Use Case Specification (Sample)

### Use Case: View Dashboard
- Actor: Faculty/Admin
- Pre-condition: Application is running.
- Primary Flow:
  1. User opens dashboard page.
  2. Frontend requests dashboard API.
  3. Backend computes dashboard stats.
  4. UI renders cards and top performers.
- Alternate Flow:
  1. If MongoDB unavailable, backend loads demo data.
  2. Dashboard is still rendered.
- Post-condition: User sees latest analytics summary.
- Termination: User navigates to other pages.

---

## Data Dictionary

| Field | Type | Description |
|---|---|---|
| student_name | string | Full name of student |
| roll_no | string | Unique student roll number |
| class | string | Academic class (10 or 12) |
| stream | string | PCM/PCB/Commerce/Arts/General |
| board | string | Board (CBSE) |
| gender | string | Male/Female/Other |
| study_hours_per_day | float | Daily study hours |
| attendance_percentage | float | Attendance percentage |
| fa1_marks | float | FA1 score |
| midterm_marks | float | Midterm score |
| preboard_marks | float | Preboard score |
| previous_class_marks | float | Previous class marks |
| subjects | object | Subject-wise marks map |
| overall_percentage | float | Computed overall score |
| predicted_board_percentage | float | Computed board prediction |
| risk_level | string | Low/Medium/High risk class |

---

## Normalization
Current design stores subject marks as an embedded object in a student document, which is acceptable for document databases (MongoDB) and read-heavy analytics.

From relational perspective:
- 1NF: Atomic values are maintained for scalar fields.
- 2NF/3NF: If transformed to relational schema, STUDENT and SUBJECT_SCORES can be split by roll_no to avoid redundancy and preserve dependency clarity.

---

# Chapter 4: Implementation, Testing, and Maintenance

## 4.1 Languages, IDEs, Tools, and Technologies
- Backend: Python, FastAPI, Motor, Pydantic
- Frontend: Next.js, React, TypeScript, Tailwind CSS
- Charts: Recharts
- Data: MongoDB, Excel dataset fallback
- Runtime: Uvicorn, Node.js

## 4.2 Testing Techniques and Test Plan
Performed testing categories:
- API functional tests for all student CRUD endpoints.
- Analytics endpoint validation for dashboard/performance/risk.
- Exception and fallback tests (Mongo unavailable).
- UI workflow tests:
  - dashboard load
  - add/edit/delete student
  - filter/sort/search
  - profile page
  - analytics chart rendering

## 4.3 Installation Instructions
Backend:
1. Create Python environment and install dependencies.
2. Configure environment variables (MONGO_URI, DATABASE_NAME, COLLECTION_NAME).
3. Run FastAPI server using Uvicorn.

Frontend:
1. Install npm dependencies.
2. Set NEXT_PUBLIC_API_URL to backend API URL.
3. Run Next.js dev server.

## 4.4 End User Instructions
1. Open dashboard for summary metrics.
2. Go to Students page to add/update/delete records.
3. Use filters and search for targeted student view.
4. Open Analytics for trends and comparison charts.

---

# Chapter 5: Results and Discussions

## 5.1 User Interface Representation
The UI includes:
- Dashboard cards and risk distribution
- Student directory (desktop table + mobile cards)
- Student profile details
- Analytics graphs (bar/line/scatter)

## 5.2 Brief Description of Modules
- Student Management Module
- Metrics Calculation Module
- Analytics Aggregation Module
- Fallback Data Module
- Visualization Module

## 5.3 Snapshots of System with Brief Details
To be inserted by student:
- Dashboard screenshot
- Students list screenshot
- Student profile screenshot
- Analytics page screenshot

## 5.4 Back End Representation
REST APIs:
- /api/students
- /api/students/{roll_no}
- /api/analytics/dashboard
- /api/analytics/performance
- /api/analytics/risk

## 5.5 Snapshots of Database Tables/Collections
To be inserted by student:
- MongoDB students collection snapshot (sample document)
- Sample response JSON for analytics

---

# Chapter 6: Summary and Conclusions
The project successfully implements a complete student performance monitoring platform with data entry, derived metric computation, and visual analytics. The architecture supports reliability through graceful fallback mechanisms and provides actionable insights for academic stakeholders.

---

# Chapter 7: Future Scope
- Role-based authentication and authorization.
- Subject-specific predictive modeling (ML-based).
- Notification system for high-risk students.
- Export reports (PDF/Excel).
- Multi-board/multi-school support.
- Historical trend tracking across sessions/years.

---

# Appendix

## Appendix A: API Summary
- GET /api/students/
- GET /api/students/{roll_no}
- POST /api/students
- PUT /api/students/{roll_no}
- DELETE /api/students/{roll_no}
- GET /api/analytics/dashboard
- GET /api/analytics/performance
- GET /api/analytics/risk

## Appendix B1: Glossary
- At-risk student: Student in High risk category based on attendance/predicted marks.
- Predicted board percentage: Average derived from FA1, Midterm, Preboard, and overall score.

## Appendix B2: To Be Determined (TBD) List
1. Student names, roll numbers, and guide details for final submission pages.
2. Final screenshots for UI and database sections.
3. Final bibliography formatting as per institute guidelines.

---

# Bibliography
1. FastAPI Documentation - https://fastapi.tiangolo.com/  
2. Next.js Documentation - https://nextjs.org/docs  
3. MongoDB Documentation - https://www.mongodb.com/docs/  
4. Recharts Documentation - https://recharts.org/  
5. Pydantic Documentation - https://docs.pydantic.dev/

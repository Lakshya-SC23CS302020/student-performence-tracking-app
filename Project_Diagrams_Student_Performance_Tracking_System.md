# Student Performance Tracking System - Diagrams

This file contains all major diagrams for the mini project report and SDS sections.

---

## 1. System Architecture Diagram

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

---

## 2. Use Case Diagram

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

---

## 3. Use Case Specification (Table)

| Field | Description |
|---|---|
| Name of Use Case | View Dashboard |
| Actor | Faculty/Admin |
| Pre-condition | Application is running |
| Primary Flow of Events | Open dashboard -> API call -> metrics computed -> UI rendered |
| Alternate Flow of Events | If MongoDB unavailable -> use demo dataset fallback |
| Post Condition | User sees updated dashboard insights |
| Use Case Termination | User navigates to another page |

---

## 4. ER Diagram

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

---

## 5. Data Flow Diagram (DFD)

### 5.1 Level 0 DFD

```mermaid
flowchart LR
    U[Faculty/Admin User] --> F[Frontend]
    F --> A[Backend API]
    A --> D[(Student Database)]
    A --> X[(Excel Demo Dataset)]
    A --> F
```

### 5.2 Level 1 DFD

```mermaid
flowchart LR
    U[User] --> F[Next.js UI]
    F --> A[FastAPI]
    A --> S1[Students CRUD Process]
    A --> S2[Analytics Process]
    S1 --> C[Metric Calculation]
    S1 --> M[(MongoDB)]
    S1 --> X[(Excel Fallback)]
    S2 --> M
    S2 --> X
    S2 --> F
    S1 --> F
```

---

## 6. Process Specification (for DFD)

### P1 - Students CRUD Process
- Input: student form data, roll number, update payload
- Steps:
  1. Validate request schema
  2. Compute metrics (overall, predicted, risk)
  3. Attempt DB operation
  4. On failure, switch to demo fallback
- Output: student record response

### P2 - Analytics Process
- Input: analytics endpoint request
- Steps:
  1. Fetch all students from DB or fallback
  2. Compute aggregate metrics
  3. Build chart-ready response objects
- Output: dashboard/performance/risk analytics

---

## 7. Control Flow Diagram (CFD)

```mermaid
flowchart TD
    S([Start]) --> R[Receive Request]
    R --> T{Route Type}
    T -->|Students CRUD| C1[Students Controller]
    T -->|Analytics| C2[Analytics Controller]
    C1 --> D{DB Available?}
    C2 --> D
    D -->|Yes| M[Mongo Query]
    D -->|No| F[Demo Fallback]
    M --> O[Build Response]
    F --> O
    O --> E([End])
```

---

## 8. Control Specification

- Controller selects route branch (Students or Analytics).
- Decision block checks DB connectivity and query success.
- If DB unavailable or throws exception, fallback handler serves demo data.
- Unified response builder returns API response to client.

---

## 9. State Transition Diagram (Risk State)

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

---

## 10. Activity Diagram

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

---

## 11. Sequence Diagram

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

---

## 12. Class Diagram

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

---

## 13. Component Diagram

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

---

## 14. Deployment Diagram

```mermaid
flowchart LR
    U[User Browser] --> FE[Next.js Frontend Server]
    FE --> BE[FastAPI Uvicorn Server]
    BE --> DB[(MongoDB Instance)]
    BE --> XL[(Excel Dataset File)]
```

---

## 15. Flowchart (Module Execution)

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

---

## 16. Package Diagram (for report section alignment)

```mermaid
flowchart TB
    P1[frontend/src/app]
    P2[frontend/src/components]
    P3[frontend/src/services]
    P4[backend/routes]
    P5[backend/models]
    P6[backend/services]
    P7[backend/db]

    P1 --> P3
    P1 --> P2
    P3 --> P4
    P4 --> P5
    P4 --> P6
    P4 --> P7
    P7 --> P6
```

---

## 17. Interface Diagram (Page Navigation)

```mermaid
flowchart LR
    D[Dashboard Page] --> S[Students Page]
    S --> P[Student Profile Page]
    D --> A[Analytics Page]
    S --> A
```

---

## Notes for Submission
- Replace placeholder labels where needed (student names/roll numbers).
- If your Word viewer does not render Mermaid, export diagrams as images and paste into DOCX.
- Keep figure numbering consistent with the report chapters.

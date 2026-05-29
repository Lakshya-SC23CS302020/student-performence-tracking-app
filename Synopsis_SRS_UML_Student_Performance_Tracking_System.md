# STUDENT PERFORMANCE TRACKING SYSTEM

## Combined Document: Synopsis + SRS + Box-Type UML Diagrams

Prepared for: B.Tech (VII Sem) Project Work-I  
Department: Computer Science and Engineering  
Institute: Medi-Caps University, Indore

Student Name(s): <Fill Here>  
University Roll No(s): <Fill Here>  
Guide Name(s): <Fill Here>  
Month-Year: April 2026

---

# PART A: SYNOPSIS (As per Synopsis Format)

## 1. Introduction
Student Performance Tracking System is a full-stack academic analytics platform used to maintain student records and evaluate academic risk. The system captures personal and academic details (marks, attendance, stream, class), computes performance metrics, and provides analytics through dashboard and charts.

The project is designed to support data-driven academic monitoring for faculty and department coordinators.

## 2. Literature Review
Most academic monitoring tools focus on static reporting and result publication. This project adds:
- Automatic prediction of board-level percentage
- Risk-level detection based on attendance and predicted performance
- Stream-wise and subject-wise analytics
- Fallback architecture for high availability when database is not reachable

## 3. Problem Definition
In many institutions, student academic tracking is manual, fragmented, and reactive. Faculty find it difficult to:
- Identify high-risk students early
- Compare class/stream performance quickly
- Track trends using a single integrated system

Hence, a centralized digital solution is required for student performance management and analytics.

## 4. Objectives
- Build a centralized student performance repository.
- Implement CRUD operations for student data.
- Compute overall percentage, predicted board percentage, and risk level.
- Provide dashboard-level summaries and trend analytics.
- Ensure graceful fallback to demo dataset if MongoDB is unavailable.

## 5. Methodology
- Requirement analysis from educational monitoring workflows.
- Backend design with FastAPI and modular service routing.
- Data model design with Pydantic schemas and MongoDB document structure.
- Frontend development with Next.js and chart-driven UI.
- Integration testing and fallback behavior validation.

## 6. References
[1] FastAPI Documentation, https://fastapi.tiangolo.com/  
[2] Next.js Documentation, https://nextjs.org/docs  
[3] MongoDB Documentation, https://www.mongodb.com/docs/  
[4] Recharts Documentation, https://recharts.org/  
[5] Pydantic Documentation, https://docs.pydantic.dev/

---

# PART B: SOFTWARE REQUIREMENTS SPECIFICATION (SRS)

## 1. Introduction

### 1.1 Purpose
This SRS specifies requirements for Student Performance Tracking System (v1.0). It defines behavior of backend APIs, frontend UI, analytics generation, and fallback data handling.

### 1.2 Document Conventions
- REQ-x format is used for unique functional requirements.
- Numeric fields indicate percentage/marks where applicable.
- API endpoints are represented as REST routes.

### 1.3 Intended Audience and Reading Suggestions
Audience:
- Developers (implementation details)
- Faculty/admin users (functional behavior)
- Testers (validation of features)
- Project evaluators (scope and architecture)

Suggested reading order: Sections 2 -> 3 -> 4 -> 5.

### 1.4 Product Scope
The software provides end-to-end student tracking and analytics for class 10/12 streams (PCM/PCB/Commerce/Arts/General), with predicted performance and risk categorization.

---

## 2. Overall Description

### 2.1 Product Perspective
This is a standalone web application consisting of:
- Next.js frontend
- FastAPI backend
- MongoDB (primary data store)
- Excel demo data fallback (secondary source)

### 2.2 Product Functions
- Student create/read/update/delete
- Student search/filter/sort
- Dashboard statistics
- Performance trend analytics
- At-risk student extraction
- Fallback behavior for DB unavailability

### 2.3 User Classes and Characteristics
- Faculty User: needs student-level and class-level analytics
- Department Coordinator: needs aggregated decision support

### 2.4 Operating Environment
- Frontend: Next.js on Node.js
- Backend: FastAPI on Python + Uvicorn
- Database: MongoDB (optional during fallback mode)
- OS: Windows/Linux/Mac compatible runtime

### 2.5 Design and Implementation Constraints
- Board field currently fixed as CBSE.
- Class field limited to values 10 and 12.
- Stream field constrained to defined enum values.
- Analytics are computed from available dataset records.

### 2.6 User Documentation
- Dashboard page
- Students directory page
- Student profile page
- Analytics page
- API route documentation (project appendix)

### 2.7 Assumptions and Dependencies
- MongoDB may be unavailable in local setup.
- Excel dataset file remains accessible for fallback.
- Network access exists between frontend and backend services.

---

## 3. External Interface Requirements

### 3.1 User Interfaces
- Responsive dashboard with KPI cards and risk distribution
- Students table/cards with filtering, sorting, searching
- Student profile with subject breakdown
- Analytics charts: bar, line, scatter

### 3.2 Hardware Interfaces
No dedicated hardware interface dependency.

### 3.3 Software Interfaces
- Frontend -> Backend: REST over HTTP
- Backend -> MongoDB: Motor async driver
- Backend -> Excel fallback: openpyxl file reader

### 3.4 Communications Interfaces
- HTTP/JSON API communication
- Environment-configurable API base URL

---

## 4. System Features

### 4.1 Student Management

#### 4.1.1 Description and Priority
Maintains student records with validation and computed metrics. Priority: High.

#### 4.1.2 Stimulus/Response Sequences
- Stimulus: user submits add/update form
- Response: backend validates and stores data, returns updated student object

#### 4.1.3 Functional Requirements
- REQ-1: System shall create a student record with required fields.
- REQ-2: System shall reject duplicate roll numbers.
- REQ-3: System shall update student record by roll number.
- REQ-4: System shall delete student record by roll number.
- REQ-5: System shall retrieve student list and individual profile.

### 4.2 Metrics Computation

#### 4.2.1 Description and Priority
Computes derived performance values. Priority: High.

#### 4.2.2 Stimulus/Response Sequences
- Stimulus: student data received
- Response: overall, predicted, risk computed and returned/stored

#### 4.2.3 Functional Requirements
- REQ-6: System shall compute overall percentage from available subject marks.
- REQ-7: System shall compute predicted board percentage using exam and overall values.
- REQ-8: System shall classify risk as Low/Medium/High using defined rules.

### 4.3 Analytics Feature

#### 4.3.1 Description and Priority
Generates dashboard and trend summaries. Priority: High.

#### 4.3.2 Stimulus/Response Sequences
- Stimulus: analytics endpoint requested
- Response: aggregated JSON payload returned

#### 4.3.3 Functional Requirements
- REQ-9: System shall provide total student count and averages.
- REQ-10: System shall provide stream comparison and exam trend data.
- REQ-11: System shall provide subject performance distribution.
- REQ-12: System shall provide marks-range histogram and at-risk list.

### 4.4 Fallback Feature

#### 4.4.1 Description and Priority
Ensures system continuity without MongoDB. Priority: High.

#### 4.4.2 Stimulus/Response Sequences
- Stimulus: DB connection/query failure
- Response: data fetched from loaded Excel demo dataset

#### 4.4.3 Functional Requirements
- REQ-13: System shall switch to demo dataset on DB unavailability.
- REQ-14: System shall continue serving students and analytics endpoints in fallback mode.

---

## 5. Nonfunctional Requirements

### 5.1 Performance Requirements
- API responses should be fast for up to around 2000 records in current implementation.
- Frontend should render dashboard and analytics interactively.

### 5.2 Safety Requirements
- No direct safety-critical operations.
- Input validation prevents malformed data from corrupting records.

### 5.3 Security Requirements
- CORS configured for development usage.
- Authentication/authorization can be added in future scope.

### 5.4 Software Quality Attributes
- Maintainability: modular route/service structure
- Reliability: DB fallback support
- Usability: responsive and searchable UI
- Testability: endpoint-oriented feature boundaries

---

## 6. Project Plan

### 6.1 Team Members
<Fill team member names here>

### 6.2 Division of Work
- Requirement analysis
- UI development
- Backend API implementation
- Testing and report preparation

### 6.3 Time Schedule
- Week 1-2: Requirement and design
- Week 3-5: Implementation
- Week 6: Testing and improvements
- Week 7: Documentation and submission

---

# PART C: FULL PROPER BOX-TYPE UML DIAGRAMS

## C1. Use Case Diagram (Box-style)

```mermaid
flowchart LR
    A[Faculty/Admin User]

    U1[View Dashboard]
    U2[Manage Students]
    U3[View Student Profile]
    U4[View Analytics]
    U5[Delete Student]
    U21[Add Student]
    U22[Update Student]
    U23[Search/Filter/Sort Students]

    A --> U1
    A --> U2
    A --> U3
    A --> U4
    A --> U5

    U2 --> U21
    U2 --> U22
    U2 --> U23
```

## C2. Class Diagram (Box-style UML)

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

    class CalculatorService {
      +calculate_overall_percentage(subjects)
      +calculate_predicted_board_percentage(fa1, midterm, preboard, overall)
      +calculate_risk_level(attendance, predicted)
      +compute_student_metrics(student_data)
    }

    StudentBase --> Subjects
    StudentInDB --|> StudentBase
    CalculatorService --> StudentInDB
```

## C3. Component Diagram (Box-style UML)

```mermaid
flowchart TB
    subgraph Frontend
      FE1[Dashboard Page]
      FE2[Students Page]
      FE3[Student Profile Page]
      FE4[Analytics Page]
      FE5[API Service Layer]
    end

    subgraph Backend
      BE1[FastAPI App]
      BE2[Students Router]
      BE3[Analytics Router]
      BE4[Calculator Service]
      BE5[Database Layer]
      BE6[Demo Data Loader]
    end

    subgraph Data
      DB[(MongoDB)]
      XL[(Excel Dataset)]
    end

    FE1 --> FE5
    FE2 --> FE5
    FE3 --> FE5
    FE4 --> FE5
    FE5 --> BE1
    BE1 --> BE2
    BE1 --> BE3
    BE2 --> BE4
    BE2 --> BE5
    BE3 --> BE5
    BE2 --> BE6
    BE3 --> BE6
    BE5 --> DB
    BE6 --> XL
```

## C4. Deployment Diagram (Box-style UML)

```mermaid
flowchart LR
    N1[Client Browser]
    N2[Next.js Frontend Runtime]
    N3[FastAPI Uvicorn Server]
    N4[(MongoDB Server)]
    N5[(Excel File Storage)]

    N1 --> N2
    N2 --> N3
    N3 --> N4
    N3 --> N5
```

## C5. Sequence Diagram (Box participants)

```mermaid
sequenceDiagram
    actor User
    participant Frontend as Next.js Frontend
    participant API as FastAPI Backend
    participant Service as Calculator Service
    participant Mongo as MongoDB
    participant Fallback as Demo Data

    User->>Frontend: Submit Add/Update Student
    Frontend->>API: POST/PUT student data
    API->>Service: compute_student_metrics()
    API->>Mongo: save/query data
    alt Mongo unavailable/error
        API->>Fallback: load/update fallback data
    end
    API-->>Frontend: JSON response
    Frontend-->>User: Render updated view
```

## C6. Activity Diagram (Box-style)

```mermaid
flowchart TD
    A[Start] --> B[Open Web App]
    B --> C{Select Module}
    C --> D[Students Module]
    C --> E[Analytics Module]
    D --> F[Submit/Fetch Student Data]
    F --> G[Compute Metrics]
    G --> H{DB Available?}
    H -->|Yes| I[Store/Read from MongoDB]
    H -->|No| J[Use Demo Dataset]
    I --> K[Render Result]
    J --> K
    E --> L[Fetch Aggregations]
    L --> M[Render Charts]
    K --> N[End]
    M --> N
```

## C7. State Diagram (Risk Level States)

```mermaid
stateDiagram-v2
    [*] --> Low
    Low --> Medium: predicted < 75
    Low --> High: attendance < 70 or predicted < 60

    Medium --> Low: predicted >= 75
    Medium --> High: attendance < 70 or predicted < 60

    High --> Medium: predicted >= 60 and attendance >= 70 and predicted < 75
    High --> Low: predicted >= 75 and attendance >= 70
```

## C8. Package Diagram (Box-style)

```mermaid
flowchart TB
    P1[frontend/src/app]
    P2[frontend/src/components]
    P3[frontend/src/services]
    P4[backend/routes]
    P5[backend/models]
    P6[backend/services]
    P7[backend/db]

    P1 --> P2
    P1 --> P3
    P3 --> P4
    P4 --> P5
    P4 --> P6
    P4 --> P7
    P7 --> P6
```

---

## Appendix A: Glossary
- SRS: Software Requirements Specification
- CRUD: Create, Read, Update, Delete
- KPI: Key Performance Indicator
- Risk Level: Category indicating academic concern level

## Appendix B: Notes for Submission
- Replace all <Fill Here> placeholders.
- If your Word processor does not render Mermaid directly, export diagrams as images and paste into DOCX.
- Keep same section numbering while transferring to final submission format.

<div align="center">

![Patient Management System API Banner](assets/banner.jpg)

# Patient Management System API

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.140.11-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Pydantic](https://img.shields.io/badge/Pydantic-v2-E92063?style=for-the-badge&logo=pydantic&logoColor=white)](https://docs.pydantic.dev/)
[![Uvicorn](https://img.shields.io/badge/Uvicorn-ASGI-2C3E50?style=for-the-badge)](https://www.uvicorn.org/)

A clean, beginner-friendly **FastAPI** learning project implementing a RESTful **Patient Management System API** with **Pydantic v2** data validation, computed health metrics (BMI & health verdict), query-based sorting, and JSON file persistence.

</div>

---

## Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [How It Works](#how-it-works)
- [Getting Started](#getting-started)
- [API Endpoints](#api-endpoints)
- [Interactive API Docs](#interactive-api-docs)
- [Pydantic Practice Examples](#pydantic-practice-examples)
- [Future Improvements](#future-improvements)

---

## Overview

This repository was built as a hands-on learning project to understand modern Python backend development using **FastAPI** and **Pydantic**. It demonstrates how to design RESTful endpoints, validate incoming request payloads, compute derived fields automatically, handle HTTP errors cleanly, and persist records in a lightweight JSON datastore.

---

## Features

- **Full CRUD Operations**: Create, read, update, and delete patient records.
- **Automatic BMI & Verdict Calculation**: Uses Pydantic `@computed_field` to automatically compute Body Mass Index (`bmi`) and classify it into `Underweight`, `Normal`, `Overweight`, or `Obese`.
- **Strict Input Validation**: Enforces types, positive numeric bounds (`gt=0`, `lt=120`), and literal gender choices (`male`, `female`, `others`) using `Annotated` and `Field`.
- **Partial Updates**: Supports selective field updates via `exclude_unset=True`, recalculating `bmi` and `verdict` whenever height or weight changes.
- **Sorting & Query Parameters**: Sort all patient records by `height`, `weight`, or `bmi` in ascending (`asc`) or descending (`desc`) order.
- **Auto-Generated Documentation**: Built-in interactive **Swagger UI** (`/docs`) and **ReDoc** (`/redoc`) powered by OpenAPI.

---

## Tech Stack

| Technology | Purpose |
| --- | --- |
| **Python 3** | Core programming language |
| **FastAPI** | High-performance web framework for building APIs |
| **Pydantic v2** | Data validation, serialization, and computed fields |
| **Uvicorn** | ASGI web server for running FastAPI |
| **JSON** | Lightweight local file storage (`patients.json`) |

---

## Project Structure

```text
FastAPI/
├── assets/
│   └── banner.jpg                  # Project banner for documentation
├── pydantic_examples/
│   └── patient_validation.py       # Standalone Pydantic validators & model practice
├── main.py                         # FastAPI application and CRUD endpoints
├── patients.json                   # Local JSON database of sample patient records
├── requirements.txt                # Project Python dependencies
├── .gitignore                      # Files and directories excluded from Git
└── README.md                       # Project documentation
```

---

## How It Works

```mermaid
flowchart LR
    Client["Client / Swagger UI"] -->|HTTP Request| FastAPI["FastAPI App (main.py)"]
    FastAPI -->|Validate & Compute BMI| Pydantic["Pydantic Models (Patient / Patient_Update)"]
    Pydantic -->|Read / Write JSON| Storage[("patients.json")]
    Storage -->|Patient Data| FastAPI
    FastAPI -->|JSON Response| Client
```

---

## Getting Started

Follow these steps to run the project locally on your machine.

### 1. Clone the Repository

```bash
git clone https://github.com/ezekielkharkongor08/fastapi-patient-api.git
cd fastapi-patient-api
```

### 2. Create and Activate a Virtual Environment

**On macOS / Linux:**

```bash
python3 -m venv venv
source venv/bin/activate
```

**On Windows (PowerShell):**

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**On Windows (Command Prompt):**

```cmd
python -m venv venv
venv\Scripts\activate.bat
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Development Server

```bash
uvicorn main:app --reload
```

The API will be available at: **`http://127.0.0.1:8000`**

---

## API Endpoints

| Method | Endpoint | Description |
| --- | --- | --- |
| `GET` | `/` | Welcome message for the Patient Management System API |
| `GET` | `/about` | Brief description of the API |
| `GET` | `/view` | Retrieve all patient records |
| `GET` | `/patient/{patient_id}` | Retrieve a single patient record by ID (e.g., `P001`) |
| `GET` | `/sort?sort_by=bmi&order=asc` | Sort patients by `height`, `weight`, or `bmi` (`asc` or `desc`) |
| `POST` | `/create` | Create a new patient record (auto-computes `bmi` and `verdict`) |
| `PUT` | `/edit{patient_id}` | Update an existing patient's details (recomputes `bmi` and `verdict`) |
| `DELETE` | `/delete/{patient_id}` | Delete a patient record by ID |

### Example: Create a Patient (`POST /create`)

**Request Body:**

```json
{
  "id": "P006",
  "name": "Aarav Patel",
  "city": "Bengaluru",
  "age": 29,
  "gender": "male",
  "height": 1.78,
  "weight": 74.5
}
```

**Response (`201 Created`):**

```json
{
  "message": "patient created successfully"
}
```

---

## Interactive API Docs

Once the server is running, open your browser and visit:

- **Swagger UI:** [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
- **ReDoc:** [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)

You can test every endpoint directly from the Swagger UI without needing Postman or `curl`.

---

## Pydantic Practice Examples

The [`pydantic_examples/patient_validation.py`](pydantic_examples/patient_validation.py) file contains standalone practice exercises exploring Pydantic v2 features:

- Built-in types (`EmailStr`, `AnyUrl`)
- Field constraints and metadata (`Field`, `Annotated`)
- `@field_validator` (`mode='before'` and `mode='after'`)
- `@model_validator` for cross-field validation rules
- `@computed_field` for derived attributes

---

## Future Improvements

- Migrate storage from `patients.json` to **SQLite** or **PostgreSQL** with SQLAlchemy
- Add automated unit and integration tests using **pytest** and FastAPI's `TestClient`
- Containerize the application with **Docker**
- Add pagination and search filtering on `/view`

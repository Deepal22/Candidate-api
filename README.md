# 🚀 Candidate Management API

A production-ready backend API built using **FastAPI** to manage candidates in a recruitment system.
Designed with clean architecture, validation, and scalable patterns.

---

## 📌 Features

* ✅ Create candidate with validation
* ✅ Get all candidates (with filtering & pagination)
* ✅ Update candidate status
* ✅ Prevent duplicate entries (email uniqueness)
* ✅ Proper HTTP status codes & error handling
* ✅ Interactive API docs (Swagger UI)

---

## 🏗️ Architecture

This project follows a **modular and scalable structure**:

```
candidate-management-api/
│
├── app/
│   ├── main.py          # Entry point
│   ├── models/          # Database models
│   ├── schemas/         # Request/response validation
│   ├── database/        # DB connection setup
│
├── requirements.txt
├── README.md
├── .gitignore
```

---

## 🛠️ Tech Stack

* **FastAPI** – Backend framework
* **SQLAlchemy** – ORM
* **SQLite** – Database
* **Pydantic** – Data validation
* **Uvicorn** – ASGI server

---

## 📡 API Endpoints

### ➕ Create Candidate

`POST /candidates`

```json
{
  "name": "John Doe",
  "email": "john@example.com",
  "skill": "Python",
  "status": "applied"
}
```

---

### 📋 Get Candidates

`GET /candidates`

Optional query params:

* `status=interview`
* `skip=0`
* `limit=10`

---

### 🔄 Update Candidate Status

`PUT /candidates/{id}/status`

```json
{
  "status": "interview"
}
```

---

## ⚠️ Error Handling

* ❌ Duplicate email → `400 Bad Request`
* ❌ Candidate not found → `404 Not Found`

---

## 🚀 Live Demo

👉 deployed link here
https://candidate-api-om6u.onrender.com/docs

---

## 💡 Future Improvements

* Authentication (JWT)
* Role-based access (Recruiter/Admin)
* PostgreSQL integration
* Docker support
* CI/CD pipeline

---

## 👨‍💻 Author

**Deepal Tembhurne**

---

## ⭐ Why This Project Stands Out

* Clean and scalable architecture
* Production-level validation & error handling
* Real database integration
* Ready for deployment

---

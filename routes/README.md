# Finance Data Processing and Access Control Backend

## 📌 Overview
This project is a backend system for managing financial records with role-based access control. It provides APIs for managing users, financial data, and dashboard analytics.

---

## 🚀 Tech Stack
- Python (Flask)
- SQLite
- Flask-JWT-Extended

---

## 🔑 Features

### 👤 User & Role Management
- Create users
- Assign roles (Viewer, Analyst, Admin)
- Role-based access control

### 💰 Financial Records
- Create, Read, Update, Delete records
- Filter records by type, category, and date

### 📊 Dashboard APIs
- Total income & expenses
- Net balance
- Category-wise totals
- Monthly trends (income vs expense)
- Recent activity

### 🔐 Access Control
- Viewer → Read only
- Analyst → Read + analytics
- Admin → Full access

### ⚠️ Validation & Error Handling
- Required fields validation
- Input validation
- Proper HTTP status codes

---

## 📡 API Endpoints

### Auth
- POST /register
- POST /login

### Records
- POST /records
- GET /records
- PUT /records/{id}
- DELETE /records/{id}

### Dashboard
- GET /dashboard/summary
- GET /dashboard/category
- GET /dashboard/monthly
- GET /dashboard/recent

---

## ⚙️ Setup Instructions

```bash
pip install -r requirements.txt
python app.py
```
---

## 🔐 Authentication

- Use JWT token in headers:

```bash
Authorization: Bearer <token>
```
---

## 🧠 Assumptions
- Authentication is simplified
- SQLite used for simplicity
- No frontend included
- Password hashing skipped for simplicity

---

## ✨ Future Improvements
- Pagination
- Search
- Deployment
- Swagger API Docs
# Role-Based Notification System

A full-stack web application that allows administrators to dispatch notifications to specific user roles or all users in real-time.

## Tech Stack
- **Frontend:** React.js (with Axios for API communication)
- **Backend:** FastAPI (Python)
- **Database:** SQLite (Relational SQL)
- **ORM:** SQLAlchemy

## Features Implemented
1. **Pre-seeded Users:** 6 users with roles (Admin, Manager, Editor, Viewer, Support).
2. **User Switcher:** A dropdown to switch between accounts without authentication.
3. **Admin Panel:** Conditional rendering allows only Admins to create and send notifications.
4. **Role-Based Filtering:** Users only receive notifications targeted at their specific role or "All" users.
5. **Persistence:** Notifications are stored in a local SQLite database and persist after server restarts.
6. **Reverse Chronological Order:** Newest notifications appear at the top.
7. **Unread Badge:** Displays the count of notifications received by the current user.

## Strategic Decisions
- **Database:** I utilized **SQLite** for this submission to ensure the application is "plug-and-play." It provides a relational structure identical to PostgreSQL but allows the recruiter to run the app immediately without configuring a local Postgres instance.
- **Backend Framework:** Used **FastAPI** for high-performance asynchronous handling and automatic documentation.

## How to Run
### 1. Backend (FastAPI)
Navigate to the backend folder and run:
```bash
pip install fastapi uvicorn sqlalchemy
python -m uvicorn main:app --reload
```
### 1. Frontend (FastAPI)
```bash
npm install
npm start
```

### 🎥 Project Demo
**Watch the video demonstration here:**  https://www.loom.com/share/aab73144cf764c86bc94823961a9e792
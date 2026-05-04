from fastapi import FastAPI, Body
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import Column, Integer, String, DateTime, create_engine, or_
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime


DB_URL = "sqlite:///./local.db"

engine = create_engine(DB_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    role = Column(String)

class Notification(Base):
    __tablename__ = "notifications"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    message = Column(String)
    target_role = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)

Base.metadata.create_all(bind=engine)

app = FastAPI()
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

@app.on_event("startup")
def seed_users():
    db = SessionLocal()
    if db.query(User).count() == 0:
        # Seeding the 6 users as required
        roles = ["Admin", "Manager", "Editor", "Viewer", "Support", "Manager"]
        for i in range(6):
            db.add(User(name=f"User {i+1}", role=roles[i]))
        db.commit()
    db.close()

@app.get("/users")
def get_users():
    db = SessionLocal()
    return db.query(User).all()

@app.get("/notifications/{role}")
def get_notifications(role: str):
    db = SessionLocal()
    return db.query(Notification).filter(
        or_(Notification.target_role == "All", Notification.target_role == role)
    ).order_by(Notification.created_at.desc()).all()

@app.post("/notifications")
def create_notification(data: dict = Body(...)):
    db = SessionLocal()
    new_notif = Notification(
        title=data["title"], 
        message=data["message"], 
        target_role=data["target"]
    )
    db.add(new_notif)
    db.commit()
    return {"status": "success"}
from fastapi import FastAPI
from database import Base, engine, SessionLocal
from models import DailyLog

app = FastAPI()

Base.metadata.create_all(bind=engine)

@app.get("/")
def home():
    return {"message": "Prep Tracker API is running"}

@app.post("/log")
def add_log(data: dict):

    db = SessionLocal()

    log = DailyLog(
        date=data["date"],
        dsa_problems=data["dsa_problems"],
        dsa_topic=data["dsa_topic"],
        ml_hours=data["ml_hours"],
        project_progress=data["project_progress"],
        notes=data["notes"]
    )

    db.add(log)
    db.commit()

    return {"message": "Entry saved"}
    

@app.delete("/delete/{log_id}")
def delete_log(log_id: int):

    db = SessionLocal()

    log = db.query(DailyLog).filter(DailyLog.id == log_id).first()

    if log:
        db.delete(log)
        db.commit()
        return {"message": "Log deleted"}

    return {"message": "Log not found"}

@app.get("/logs")
def get_logs():

    db = SessionLocal()

    logs = db.query(DailyLog).all()

    return logs
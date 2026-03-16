from sqlalchemy import Column, Integer, String
from database import Base

class DailyLog(Base):
    __tablename__ = "daily_logs"

    id = Column(Integer, primary_key=True, index=True)
    date = Column(String)
    dsa_problems = Column(Integer)
    dsa_topic = Column(String)
    ml_hours = Column(Integer)
    project_progress = Column(String)
    notes = Column(String)
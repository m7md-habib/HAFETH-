# database/db.py
from sqlalchemy import create_engine, Column, Integer, String, Date
from sqlalchemy.orm import declarative_base, sessionmaker
from datetime import date
from sqlalchemy import Column, Boolean

engine = create_engine("sqlite:///hafeth.db", echo=False)
Base = declarative_base()

alert_sent = Column(Boolean, default=False)

class Product(Base):
    __tablename__ = "products"  # صححنا الاسم
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    expiry_date = Column(Date)
    added_at = Column(Date, default=date.today)
    image_path = Column(String, nullable=True)


Base.metadata.create_all(engine)

SessionLocal = sessionmaker(bind=engine)

from sqlalchemy import Column, Integer, String, JSON,ForeignKey
from app.db.base import Base
from sqlalchemy.orm import relationship


class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    password = Column(String)


class Group(Base):
    __tablename__ = "groups"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    medicines = relationship("Medicine", back_populates="group")


class Medicine(Base):  # ✅ inherit from Base
    __tablename__ = "medicine"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    frequency = Column(String, index=True)
    duration = Column(JSON, index=True)  # ✅ JSON type
    instruction = Column(String, index=True)  # ✅ spelling fixed
    group_id = Column(Integer, ForeignKey("groups.id"))  # ✅ FK
    group = relationship("Group", back_populates="medicines")  # ✅ relation


from sqlalchemy import Column, Integer, String, Date, Text
from database import Base
from datetime import date

# ============================================================
# STUDENT TABLOSU
# Öğrenci bilgilerini ve yüz embedding'ini saklar.
# ============================================================

class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    student_no = Column(String, unique=True, nullable=False)
    class_name = Column(String, nullable=False)
    face_embedding = Column(Text, nullable=True)
    # InsightFace tarafından üretilen 512 boyutlu yüz vektörü (JSON string olarak tutulur)


# ============================================================
# ATTENDANCE TABLOSU
# Her yoklama girişini tutar. (Öğrenci + Ders + Tarih)
# ============================================================

class Attendance(Base):
    __tablename__ = "attendance"

    # Her yoklama için benzersiz kayıt ID
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, nullable=False)
    student_name = Column(String, nullable=False)
    student_no = Column(String, nullable=False)
    lesson_name = Column(String, nullable=False)  # <-- EKLENDİ
    date = Column(Date, default=date.today)

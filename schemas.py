from pydantic import BaseModel
from typing import Optional, List


# ======================================================
# Öğrenci oluşturulurken API'nin beklediği veri şeması
# (Yeni kayıt → POST /students/create_with_face)
# ======================================================
class StudentCreate(BaseModel):
    name: str
    student_no: str
    class_name: str

# ======================================================
# API üzerinden öğrenci bilgisi döndürülürken kullanılan şema
# - Veritabanı modelindeki Student tablosunun dışa açılan hali
# ======================================================
class StudentOut(BaseModel):
    id: int
    name: str
    student_no: str
    class_name: str
    face_embedding: Optional[str]

    class Config:
        from_attributes = True # SQLAlchemy modelini otomatik Pydantic'e çevirir


# ======================================================
# Yoklama listesinin frontend'e gönderilen formatı
# - Attendance tablosundaki bir satırı temsil eder
# ======================================================
class AttendanceOut(BaseModel):
    attendance_id: int
    student_no: str
    student_name: str
    date: str
    lesson_name: str   # <-- EKLENDİ

    class Config:
        from_attributes = True


# ======================================================
# Yüz tanıma sırasında backend → frontend'e dönen yanıt yapısı
# - recognized = True → öğrenci bulundu
# - recognized = False → yeni öğrenci kayıt ekranı açılması gerekir
# ======================================================
class FaceResponse(BaseModel):
    recognized: bool
    student_id: Optional[int] = None
    student_name: Optional[str] = None
    student_no: Optional[str] = None
    message: str
    embedding: Optional[List[float]] = None
    # Eğer tanınmadıysa → yeni öğrenci kaydı için yüz embedding'i gönderilir

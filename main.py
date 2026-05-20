from fastapi import FastAPI, UploadFile, File, Depends, Body, Form
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
from database import Base, engine, SessionLocal
from models import Student, Attendance
from schemas import StudentOut, AttendanceOut, FaceResponse
from face_engine import FaceEngine
from datetime import date
import json
import math

app = FastAPI()

# =====================================================
#  CORS AYARI → Tarayıcıdan API'ya erişime izin verir
# =====================================================
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# =====================================================
#  VERİTABANI BAŞLATMA
# =====================================================
Base.metadata.create_all(bind=engine)

def get_db():
    """
    Her istek için geçici bir DB oturumu açılır.
    İşlem bitince otomatik kapanır.
    FastAPI’nin dependency mekanizmasıdır.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# =====================================================
#  YÜZ TANIMA MOTORU
# =====================================================
face_engine = FaceEngine()

# =====================================================
#  STATİK DOSYA YÖNETİMİ (HTML + JS)
# =====================================================
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
def home():
    """Ana sayfa HTML dosyasını döner."""
    return FileResponse("static/index.html")


# =====================================================
#  COSINE SIMILARITY — Embedding karşılaştırma algoritması
# =====================================================
def cosine_similarity(vec1, vec2):
    """
    Cosine Similarity = yüz vektörlerinin benzerlik ölçüsü.
    +1 → tamamen aynı kişi
    0  → benzerlik yok
    -1 → zıt
    """
    dot = sum(a*b for a,b in zip(vec1, vec2))
    mag1 = math.sqrt(sum(a*a for a in vec1))
    mag2 = math.sqrt(sum(b*b for b in vec2))
    if mag1 == 0 or mag2 == 0:
        return -1
    return dot / (mag1 * mag2)


# =====================================================
#  YÜZ TANIMA → Yoklama Alma Süreci
# =====================================================
@app.post("/api/face/recognize", response_model=FaceResponse)
async def recognize_face(
    file: UploadFile = File(...),
    lesson_name: str = Form(...),   # <-- DERS BİLGİSİ BURADA
    db: Session = Depends(get_db)
):
    """
    1) Kameradan gelen görüntüyü alır
    2) FaceEngine ile embedding üretir
    3) Tüm öğrenci kayıtları ile benzerliğini karşılaştırır
    4) Eşik değeri geçilirse yoklamaya ekler
    """

 # Kameradan gelen frame okunur
    image_bytes = await file.read()

    # Embedding üretimi (yüz tespiti + vektör çıkartma)
    embedding = face_engine.get_embedding(image_bytes)

    if embedding is None:
        return FaceResponse(recognized=False, message="Yüz bulunamadı.")
    
# Tüm kayıtlı öğrenciler alınır
    students = db.query(Student).filter(Student.face_embedding != None).all()

    best_sim = -1
    best_student = None

# Öğrenci embeddingleri ile karşılaştırma
    for stu in students:
        sim = cosine_similarity(json.loads(stu.face_embedding), embedding)

        if sim > best_sim:
            best_sim = sim
            best_student = stu

    threshold = 0.42 # yüz tanıma eşiği

    # ----------------------
    # ÖĞRENCİ TANINDI
    # ----------------------
    if best_student and best_sim >= threshold:

# Aynı derste bugün zaten yoklama alınmış mı?
        existing = db.query(Attendance).filter(
            Attendance.student_id == best_student.id,
            Attendance.lesson_name == lesson_name,
            Attendance.date == date.today()
        ).first()

        if existing:
            return FaceResponse(
                recognized=True,
                student_id=best_student.id,
                student_no=best_student.student_no,
                student_name=best_student.name,
                message=f"{lesson_name} dersi için yoklaması zaten alınmış."
            )
        
# İlk kez tanındı → Yoklama kaydet
        att = Attendance(
            student_id=best_student.id,
            student_name=best_student.name,
            student_no=best_student.student_no,
            lesson_name=lesson_name,   # <-- DERS EKLENDİ
            date=date.today(),
        )
        db.add(att)
        db.commit()

        return FaceResponse(
            recognized=True,
            student_id=best_student.id,
            student_no=best_student.student_no,
            student_name=best_student.name,
            message=f"{lesson_name} dersi için yoklama alındı."
        )

    return FaceResponse(
        recognized=False,
        message="Yeni öğrenci bulundu.",
        embedding=embedding
    )


# =============================
# YENİ ÖĞRENCİ KAYIT
# =============================
@app.post("/api/students/create_with_face", response_model=StudentOut)
def create_with_face(data: dict = Body(...), db: Session = Depends(get_db)):
    """
    Yeni öğrenciyi yüz embedding'i ile birlikte kaydeder.
    """

    new_student = Student(
        name=data["name"],
        student_no=data["student_no"],
        class_name=data["class_name"],
        face_embedding=json.dumps(data["embedding"])
    )

    db.add(new_student)
    db.commit()
    db.refresh(new_student)

    return new_student


# =============================
# BUGÜNKÜ YOKLAMA
# =============================
@app.get("/api/attendance/today", response_model=list[AttendanceOut])
def get_today(lesson: str, db: Session = Depends(get_db)):
    """
    Seçilen ders için bugünkü yoklamayı listeler.
    """

    rows = db.query(Attendance).filter(
        Attendance.date == date.today(),
        Attendance.lesson_name == lesson
    ).all()

    return [
        AttendanceOut(
            attendance_id=r.id,
            student_no=r.student_no,
            student_name=r.student_name,
            date=str(r.date),
            lesson_name=r.lesson_name
        )
        for r in rows
    ]

# 🎓 Yüz Tanıma ile Yoklama Sistemi

Bu proje, yüz tanıma teknolojisi kullanılarak geliştirilen web tabanlı akıllı yoklama sistemidir. Sistem sayesinde öğrencilerin yüzleri kamera üzerinden algılanarak otomatik yoklama işlemi gerçekleştirilmektedir.

Proje kapsamında FastAPI tabanlı bir backend sistemi, web arayüzü, veritabanı yapısı ve yapay zeka destekli yüz doğrulama mekanizması geliştirilmiştir.

---

# 🚀 Proje Özellikleri

- Gerçek zamanlı kamera kullanımı
- Kamera üzerinden otomatik yüz tanıma
- Ders bazlı yoklama sistemi
- Günlük yoklama listeleme
- Yeni öğrenci kayıt sistemi
- Web tabanlı kullanıcı arayüzü
- Embedding tabanlı yüz eşleştirme
- Cosine Similarity algoritması ile yüz karşılaştırma
- SQLite veritabanı desteği
- FastAPI tabanlı backend mimarisi

---

# 🤖 Yüz Tanıma Sistemi Nasıl Çalışır?

Sistem çalışma mantığı şu şekildedir:

1. Tarayıcı üzerinden kamera açılır
2. Kameradan görüntü alınır
3. Görüntü backend sistemine gönderilir
4. Yüz tespiti yapılır
5. Yüz embedding verisi oluşturulur
6. Veritabanındaki kayıtlı embedding verileri ile karşılaştırılır
7. Cosine Similarity algoritması ile en benzer kullanıcı bulunur
8. Eşik değeri sağlanırsa otomatik yoklama oluşturulur

Tanınmayan kullanıcılar için sistem yeni öğrenci kaydı oluşturabilmektedir.

---

# 📚 Desteklenen Dersler

- Veri Madenciliği
- İşletim Sistemleri
- Proje Yönetimi
- Sayısal Görüntü İşleme
- Siber Güvenlik
- Python Programlama

---

# 🛠️ Kullanılan Teknolojiler

- Python
- FastAPI
- OpenCV
- InsightFace
- SQLite
- SQLAlchemy
- HTML
- CSS
- JavaScript

---

# 📂 Proje Yapısı

```bash
database.py
face_engine.py
main.py
models.py
schemas.py
static/
face_models/
▶️ Kurulum
Gereksinimler
Python 3.10+
pip
Gerekli Paketlerin Kurulumu
pip install -r requirements.txt
Uygulamayı Çalıştırma
uvicorn main:app --reload
Tarayıcıdan Açma
http://127.0.0.1:8000
📌 Proje Amacı

Bu proje, klasik yoklama sistemlerini daha hızlı, düzenli ve otomatik hale getirmek amacıyla geliştirilmiştir. Yapay zeka destekli yüz doğrulama sistemi sayesinde manuel yoklama ihtiyacının azaltılması hedeflenmiştir.

Proje aynı zamanda görüntü işleme, web tabanlı uygulama geliştirme ve yapay zeka destekli doğrulama sistemleri üzerine akademik bir çalışma niteliği taşımaktadır.

🧪 Test Süreci

Proje geliştirme sürecinde farklı kullanıcılar üzerinde çeşitli testler gerçekleştirilmiştir.

Yapılan denemelerde:

sistemin temel yoklama işlemlerini başarılı şekilde gerçekleştirdiği,
farklı yüz açılarında çalışabildiği,
bazı durumlarda maske, gözlük ve şapka kullanımında da kullanıcıyı tanımaya devam ettiği gözlemlenmiştir.

Ayrıca gerçek zamanlı görüntü işleme süreçlerinde performans gecikmeleri gözlemlenmiş ve sistemin ilerleyen süreçlerde optimize edilmesi hedeflenmiştir.

🔮 Gelecek Çalışmalar
Daha büyük veri setleri ile test yapılması
Sistem performansının optimize edilmesi
Mobil platform desteği
Daha gelişmiş yapay zeka modellerinin entegrasyonu
Güvenlik ve personel kontrol sistemlerine entegrasyon

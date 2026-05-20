const video = document.getElementById("video");
const canvas = document.getElementById("canvas");
const statusBox = document.getElementById("status");
const attendanceList = document.getElementById("attendance-list");

const btnStartCamera = document.getElementById("btnStartCamera");
const btnRecognize = document.getElementById("btnRecognize");
const btnTodayAttendance = document.getElementById("btnTodayAttendance");
const lessonSelect = document.getElementById("lessonSelect");

// ============================================
// DURUM MESAJI – Kullanıcıya işlem sonucunu bildirir
// ============================================
function setStatus(message, ok = true) {
    statusBox.textContent = message;
    statusBox.className = ok ? "ok" : "err";
}

// ================================
// KAMERA BAŞLAT– Tarayıcıdan video akışı alınır
// ================================
async function startCamera() {
    try {
        const stream = await navigator.mediaDevices.getUserMedia({
            video: { facingMode: "user" },
            audio: false
        });

        video.srcObject = stream;

        await new Promise(resolve => {
            video.onloadedmetadata = () => {
                video.play();
                resolve();
            };
        });

        setStatus("Kamera başarıyla başlatıldı.", true);

    } catch (err) {
        setStatus("Kamera açılamadı: " + err.message, false);
    }
}

// ================================
// FRAME YAKALAMA – Tanıma için kameradan tek kare resim alınır
// ================================
function captureFrameToBlob() {
    if (!video.videoWidth) {
        setStatus("Kamera henüz hazır değil.", false);
        return null;
    }

    canvas.width = video.videoWidth;
    canvas.height = video.videoHeight;

    const ctx = canvas.getContext("2d");
    ctx.drawImage(video, 0, 0);


    // → Fotoğraf FastAPI’ye gönderilecek şekilde JPEG blob’a dönüştürülüyor
    return new Promise(resolve => {
        canvas.toBlob(blob => resolve(blob), "image/jpeg", 0.9);
    });
}

// ======================================================================
// YÜZ TANIMA – frame'i backend'e gönderir, embedding eşleşmesi backend'de yapılır
// ======================================================================
async function recognizeFace() {
    const blob = await captureFrameToBlob();
    if (!blob) return;

// → Tanıma isteği için fotoğraf + seçilen ders gönderiliyor
    const formData = new FormData();
    formData.append("file", blob);
    formData.append("lesson_name", lessonSelect.value);

    const res = await fetch("/api/face/recognize", {
        method: "POST",
        body: formData
    });

    const data = await res.json();

// → Eğer kişi tanındıysa yoklama işlendi mesajı gelir
    if (data.recognized) {
        return setStatus(data.message, true);
    }

// → Tanınmazsa sistem embedding’i döndürür ve yeni öğrenci kaydı yapılır
    if (!data.recognized && data.embedding) {
        const name = prompt("Yeni öğrenci adı:");
        const no = prompt("Öğrenci numarası:");

        if (!name || !no)
            return setStatus("Kayıt iptal edildi.", false);

        // Yeni öğrenci kayıt isteği
        const saveRes = await fetch("/api/students/create_with_face", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
                name: name,
                student_no: no,
                class_name: lessonSelect.value,// → Bu kişinin hangi ders için geldiği
                embedding: data.embedding
            })
        });

        const sData = await saveRes.json();
        return setStatus("Yeni öğrenci kaydedildi: " + sData.name, true);
    }

    setStatus(data.message, false);
}

// ====================================================================
// GÜNÜN YOKLAMASI – Seçilen ders için bugünkü tüm yoklamaları çeker
// ====================================================================
async function loadTodayAttendance() {
    const res = await fetch(`/api/attendance/today?lesson=${lessonSelect.value}`);
    const data = await res.json();

    if (!data.length) {
        attendanceList.textContent = "Bu ders için bugün yoklama yok.";
        return;
    }

// → Liste sade formatta yazdırılır
    attendanceList.textContent = data
    .map(r => `${r.student_name} | ${r.student_no} | ${r.date} | ${r.lesson_name}`)
    .join("\n");

}

// ============================================
// EVENTLER – Butonlar fonksiyonlara bağlanıyor
// ============================================
btnStartCamera.onclick = startCamera;
btnRecognize.onclick = recognizeFace;
btnTodayAttendance.onclick = loadTodayAttendance;

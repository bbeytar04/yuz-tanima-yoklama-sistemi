import cv2
import numpy as np
from insightface.app import FaceAnalysis

class FaceEngine:
    def __init__(self):
        """
        FaceAnalysis modeli yüklenir.
        - buffalo_l modeli: yüksek doğruluklu yüz tanıma modeli
        - ctx_id = -1 → CPU modunda çalıştır (GPU olmayan sistemler için zorunlu)
        - det_size = (320, 320) → yüz tespit çözünürlüğü (daha hızlı + stabil)
        """
        self.app = FaceAnalysis(name="buffalo_l")
        self.app.prepare(ctx_id=-1, det_size=(320, 320))

    def get_embedding(self, image_bytes: bytes):
        """
        Kameradan gelen görüntü (image_bytes) işlenir,
        yüz tespit edilir ve yüzün 'embedding' adı verilen
        512 boyutlu matematiksel vektörü üretilir.

        Embedding → kişiye özgü yüz ID kodu
        Sistemin tanımayı bu kodlar üzerinden yapmasını sağlar.
        """
        np_arr = np.frombuffer(image_bytes, np.uint8)
        img = cv2.imdecode(np_arr, cv2.IMREAD_COLOR)

# Görüntü okunamadıysa None döner
        if img is None:
            return None
        
# InsightFace ile yüz tespiti
        faces = self.app.get(img)
        if not faces:
            return None

        faces = sorted(faces, key=lambda x: (x.bbox[2]-x.bbox[0])*(x.bbox[3]-x.bbox[1]), reverse=True)
        
         # Embedding → yüz tanımada kullanılan matematiksel vektör
        return faces[0].embedding.tolist()

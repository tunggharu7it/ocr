import base64
import cv2
import flask
import numpy as np
import pytesseract

app = flask.Flask(__name__)

# Load Haar cascade để phát hiện khuôn mặt
face_cascade = cv2.CascadeClassifier('/app/haarcascade_frontalface_default.xml')

# ---------------------------
# API cho KServe (base64 JSON)
# ---------------------------
@app.route('/upload', methods=['POST'])
def upload():
    if 'file' not in flask.request.files:
        return {"error": "Không có file được gửi"}, 400
    
    file = flask.request.files['file']
    img_bytes = file.read()
    img_np = np.frombuffer(img_bytes, np.uint8)
    img = cv2.imdecode(img_np, cv2.IMREAD_COLOR)
    
    if img is None:
        return {"error": "Hình ảnh không hợp lệ"}, 400
    
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.3, 5)
    if len(faces) == 0:
        return {"error": "Không phát hiện được khuôn mặt"}, 400
    
    # Lấy khuôn mặt lớn nhất
    faces = sorted(faces, key=lambda f: f[2] * f[3], reverse=True)
    x, y, w, h = faces[0]
    portrait = img[y:y+h, x:x+w]
    
    # Encode portrait sang base64
    _, buffer = cv2.imencode('.jpg', portrait)
    portrait_base64 = base64.b64encode(buffer).decode('utf-8')
    
    # Trả về chỉ base64
    return {"portrait": portrait_base64}


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)

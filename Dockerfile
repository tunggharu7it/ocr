FROM python:3.9-slim

# Cài đặt các phụ thuộc hệ thống cho Tesseract và OpenCV
RUN apt-get update && apt-get install -y \
    tesseract-ocr \
    # Hỗ trợ tiếng Việt; thêm các ngôn ngữ khác nếu cần
    tesseract-ocr-vie \
    libtesseract-dev \
    libopencv-dev \
    && rm -rf /var/lib/apt/lists/*

# Sao chép và cài đặt các phụ thuộc Python
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Tải tệp Haar cascade
COPY haarcascade_frontalface_default.xml /app/haarcascade_frontalface_default.xml

# Sao chép các tệp ứng dụng
COPY app.py /app/app.py

# Thiết lập thư mục làm việc
WORKDIR /app

# Mở cổng
EXPOSE 8080

# Chạy ứng dụng
CMD ["python", "app.py"]
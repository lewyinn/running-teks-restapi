# Running Text & Auth REST API Modular Setup

Backend REST API modular berbasis **Python Flask** & **Flask-RESTX** dengan dokumentasi interaktif **Swagger UI**.

---

## 📁 Struktur Folder Project Modular

```
running-teks/
├── app/
│   ├── __init__.py          # App Factory & Inisialisasi Swagger UI
│   ├── config.py            # Konfigurasi Aplikasi (Host, Port, Secret Key)
│   ├── routes/              # Folder Endpoint (Controllers)
│   │   ├── __init__.py
│   │   ├── auth.py          # [Endpoint 1] POST /api/v1/auth/login
│   │   └── running_text.py  # [Endpoint 2] GET /api/v1/running-text
│   │                        # [Endpoint 3] POST /api/v1/running-text
│   ├── services/            # Folder Logika Bisnis (Business Logic)
│   │   ├── __init__.py
│   │   ├── auth_service.py
│   │   └── running_text_service.py
│   └── models/              # Folder Data Schema / Database Models Placeholder
│       └── __init__.py
├── run.py                   # Main File Entrypoint Server
├── requirements.txt         # Package Dependencies
└── README.md                # Dokumentasi Project
```

---

## 📌 3 API Endpoint yang Tersedia:

1. `POST /api/v1/auth/login` (Auth Login)
2. `GET /api/v1/running-text` (Ambil Data Running Text)
3. `POST /api/v1/running-text` (Update Data Running Text)

---

## 🚀 Cara Menjalankan Project

1. Install Dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Jalankan Server:
   ```bash
   python run.py
   ```

3. Akses Swagger UI Docs:
   - **Swagger Docs**: [http://localhost:5000/docs](http://localhost:5000/docs)

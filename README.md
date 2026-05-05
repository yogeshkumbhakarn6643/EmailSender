# EmailSender
email sent in background using Celery and redis


# 🚀 Celery Email Sender (Django + DRF + Redis)

## 📌 Project Overview

This project demonstrates how to use **Celery with Redis** in a Django REST Framework (DRF) application to send emails asynchronously (background processing).

Instead of sending emails directly (which blocks API response), Celery handles it in the background — improving performance and scalability.

---

## 🛠️ Tech Stack

* Python
* Django
* Django REST Framework (DRF)
* Celery
* Redis (Message Broker)

---

## ⚙️ Features

* Send emails asynchronously using Celery
* Fast API response (non-blocking)
* Retry mechanism on failure
* Simple REST API to trigger email

---

## 📂 Project Setup

### 🔹 1. Clone Repository

```bash
git clone <your-repo-link>
cd <your-project-folder>
```

---

### 🔹 2. Create Virtual Environment

```bash
python -m venv myenv
myenv\Scripts\activate   # Windows
```

---

### 🔹 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 🔹 4. Setup Environment Variables (IMPORTANT)

Update your `settings.py`:

```python
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'your_email@gmail.com'
EMAIL_HOST_PASSWORD = 'your_app_password'
```

👉 Use Gmail App Password (not your normal password)

---

## ▶️ Running the Project

You need **3 terminals** running simultaneously.

---

### 🖥️ Terminal 1 → Start Redis

```bash
cd C:\Redis
.\redis-server.exe
```

---

### 🖥️ Terminal 2 → Start Celery Worker

```bash
celery -A sendemail worker --pool=solo --loglevel=info
```

---

### 🖥️ Terminal 3 → Run Django Server

```bash
python manage.py runserver
```

---

## 🔗 API Endpoint

### 👉 Send Email

```http
GET /send-mail/?email=example@gmail.com
```

---

## 📬 Example Response

```json
{
  "message": "Email task triggered",
  "email": "example@gmail.com"
}
```

---

## 🔄 How It Works

1. User calls API
2. Django triggers Celery task
3. Task goes to Redis queue
4. Celery worker processes task
5. Email is sent in background

---

## ⚠️ Important Notes

* Redis must be running before Celery
* Celery must run with `--pool=solo` on Windows
* Use App Password for Gmail authentication

---

## 📌 Future Improvements

* HTML Email Templates
* Task Status Tracking API
* Celery Beat (Scheduled Tasks)
* Bulk Email System

---

## 👨‍💻 Author

Yogesh

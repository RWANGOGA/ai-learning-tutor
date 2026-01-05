# 🎓 AI Learning Tutor (Uganda Curriculum)

A professional AI-powered learning platform with a **Royal Blue & Sunset Orange** dashboard. This project features a Next.js frontend and a Django REST Framework backend with manual admin controls for student XP points and levels.

## 🌟 Key Features
- **Student Dashboard**: Real-time XP tracking (Sunset Orange badge) and Level display.
- **Admin Command Center**: Manually update student points, levels, and languages via Django Admin.
- **Bilingual Support**: Prepared for English and Luganda integration.
- **Curriculum Focused**: Supports P7, S1, S4, and S6 levels.

---

## 🏗️ Project Architecture
The project is split into two main directories:
- `/frontend`: Next.js, Tailwind CSS, Lucide Icons.
- `/backend`: Django, SQLite, JWT Authentication.

---

## 🛠️ Installation & Setup

### 1. Backend Setup (Django)
```bash
cd backend
python -m venv venv
# Activate on Windows:
.\venv\Scripts\activate 
# Activate on Mac/Linux:
source venv/bin/activate

pip install django djangorestframework django-cors-headers djangorestframework-simplejwt Pillow
python manage.py migrate
python manage.py createsuperuser  # Create your admin login
python manage.py runserver 8001
# Modern Hybrid Tech Blog (Django + FastAPI) 🚀

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Python](https://img.shields.io/badge/python-3.12-blue.svg)
![Django](https://img.shields.io/badge/django-5.0-green.svg)
![FastAPI](https://img.shields.io/badge/fastapi-0.109-teal.svg)
![TailwindCSS](https://img.shields.io/badge/tailwindcss-3.4-sky.svg)

**Recommended Repo Name:** `django-fastapi-hybrid-blog`

## 📖 Project Description

A next-generation blogging platform that bridges the gap between traditional web frameworks and modern async APIs. This project demonstrates a **Hybrid Architecture** where **Django** handles the Server-Side Rendered (SSR) frontend and ORM, while **FastAPI** powers a high-performance, asynchronous REST API, both running on a single ASGI server.

Designed with a "Resume-Ready" mindset, it features a premium **Glassmorphism UI** built with Tailwind CSS, strict security practices, and a production-grade folder structure.

## ✨ Key Features

### 🖥️ Hybrid Core
-   **Single ASGI Server**: Django and FastAPI running side-by-side on Uvicorn.
-   **Shared ORM**: FastAPI endpoints directly access Django models using `asgiref`.

### 🎨 Modern UI (Tailwind CSS)
-   **Glassmorphism Design**: Premium aesthetic with translucent cards and shadows.
-   **Responsive Layout**: Mobile-first navigation, hero sections, and footers.
-   **Clean Forms**: Custom form widgets with proper placeholders and validation styling.

### 🔒 Enhanced Security
-   **Strict JWT Auth**: API uses `HTTPBearer` scheme (Lock Icon in Swagger) with standard "Bearer <token>" header.
-   **Password Policy**: Custom validator enforcing special characters (`!@#$%^&*`).
-   **Static OTP**: Multi-factor authentication simulation for login security.

### 📸 Multimedia
-   **Image Uploads**: Full support for cover images on blog posts using `Pillow`.
-   **Media Serving**: Configured for local development handling of user-uploaded content.

## 🛠️ Technology Stack
*   **Backend**: Python 3.12, Django 5.x, FastAPI 0.109
*   **Database**: SQLite (Dev), manageable via Django Admin
*   **Frontend**: HTML5, Tailwind CSS (CDN), JavaScript
*   **Auth**: Python-Jose (JWT), Passlib (Bcrypt)

## 🚀 Quick Start

### 1. clone the repository
```bash
git clone https://github.com/yourusername/django-fastapi-hybrid-blog.git
cd django-fastapi-hybrid-blog
```

### 2. Setup Virtual Environment
```bash
python -m venv venv
# Windows
.\venv\Scripts\Activate.ps1
# Mac/Linux
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
# Ensure Pillow is installed if you see ImageField errors
pip install Pillow
```

### 4. Run the Server
Use Uvicorn to run the unified application:
```bash
uvicorn myproject.asgi:application --reload --port 8002
```

### 5. Access the App
*   **Website**: [http://127.0.0.1:8002/](http://127.0.0.1:8002/)
*   **API Docs**: [http://127.0.0.1:8002/api/docs](http://127.0.0.1:8002/api/docs)

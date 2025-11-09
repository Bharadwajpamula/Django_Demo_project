# Django Demo Project - Personal Portfolio

This is a simple Django project (`demoproject`) that demonstrates serving a modern, responsive personal portfolio website. It uses the "Personal Shape" (TemplateMo 593) frontend template and includes a few basic views to showcase different Django response types.

## Features

- **Modern Portfolio Page:** Serves a full, responsive portfolio website from the `/portfolio/` URL.
- **Simple API Endpoint:** A view at `/services/` returns a JsonResponse with sample data.
- **Simple HTTP Response:** A basic view at `/about/` returns a simple HttpResponse with text.
- **Django Admin:** The standard Django admin panel is configured and enabled.
- **Static File Serving:** Correctly configured to serve static files (CSS, JS) for the frontend template.

## Technology Stack

- **Backend:** Python, Django (v5.2.7)
- **Database:** SQLite 3 (default, included)
- **Frontend:** HTML, CSS (TemplateMo 593), JavaScript

---

## 🚀 Setup and Installation

Follow these steps to get the project running locally.

### 1. Prerequisites

- Python 3.10 or newer
- pip (Python package installer)

### 2. Clone the Repository

```bash
git clone https://github.com/your-username/demoproject.git
cd demoproject
```

### 3. Create a Virtual Environment (Recommended)

**On macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**On Windows:**
```bash
python -m venv venv
.env\Scriptsctivate
```

### 4. Install Dependencies

This project's main dependency is Django.

```bash
pip install Django
```

> 💡 For a production-ready project, create a `requirements.txt` file using:
> ```bash
> pip freeze > requirements.txt
> ```
> and install from it:
> ```bash
> pip install -r requirements.txt
> ```

### 5. Apply Migrations

The repository includes an existing `db.sqlite3` file, but you can run migrate to ensure the schema is up to date or to create it from scratch if you delete the file.

```bash
python manage.py migrate
```

### 6. Create a Superuser (Optional)

To access the Django admin panel at `/admin/`, you'll need a superuser.

```bash
python manage.py createsuperuser
```

You will be prompted to create a username, email, and password.

### 7. Run the Development Server

```bash
python manage.py runserver
```

---

## 🌐 Accessing the Project

Once the server is running, open the following URLs in your browser:

- **Portfolio Page:** http://127.0.0.1:8000/portfolio/
- **Services API:** http://127.0.0.1:8000/services/
- **About Page:** http://127.0.0.1:8000/about/
- **Admin Panel:** http://127.0.0.1:8000/admin/

---

## Project Structure

```
demoproject/
├── demoproject/          # Main Django project configuration
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py       # Project settings
│   ├── urls.py           # URL routing
│   ├── views.py          # Project-level views
│   └── wsgi.py
├── demo/                 # 'demo' app
│   ├── migrations/
│   └── ...
├── static/               # Static files (CSS/JS)
│   ├── templatemo-personal-javascripts.js
│   └── templatemo-personal-style.css
├── templates/            # HTML Templates
│   └── index.html        # (File not provided, but referenced)
├── db.sqlite3            # SQLite database file
└── manage.py             # Django management utility
```

---

**Author:** Bharadwaj 
**License:** MIT  
**Template Source:** [TemplateMo 593 Personal Shape](https://templatemo.com/tm-593-personal-shape)

# Pritam Vlogs

A mobile-first personal vlogs website built with Django.

## Setup Instructions

### 1. Install Dependencies
Ensure you have Python installed.
```bash
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
```
(Note: `requirements.txt` should be generated, or manually install `django python-dotenv`)

### 2. Environment Variables
The `.env` file is already configured for local development.
For production, change `DEBUG=False` and set a strong `SECRET_KEY`.

### 3. Database Migrations
Run the following commands to set up the database:
```bash
python manage.py migrate
```

### 4. Create Superuser
To access the admin panel, create a superuser:
```bash
python manage.py createsuperuser
```

### 5. Run Server
Start the development server:
```bash
python manage.py runserver
```

Visit `http://127.0.0.1:8000/` to see the site.
Visit `http://127.0.0.1:8000/admin/` to manage posts and categories.

## Features
- **Mobile-First Design**: Horizontal scrollable tabs, responsive layout.
- **Dark Theme**: Easy on the eyes.
- **Categories**: Tech, Finance, Green World, Politics, Me.
- **Soft Delete**: Uncheck `is_active` to hide posts instead of deleting.

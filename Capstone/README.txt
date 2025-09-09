Little Lemon - Django REST Framework Capstone
===========================================

Overview
--------
This project is a Django 5 + Django REST Framework backend for the Little Lemon restaurant. It serves static pages (Home, About), connects to a MySQL database, and exposes RESTful CRUD APIs for menu items and table bookings. It also includes user registration and JWT-based authentication, plus unit tests.

Stack
-----
- Python 3.11
- Django 5+
- Django REST Framework (latest)
- SimpleJWT for JWT auth
- MySQL database (with optional SQLite fallback for local dev)

Project Structure
-----------------
- manage.py
- littlelemon/ (project)
- restaurant/ (app: models, serializers, views, urls, tests)
- templates/ (Home, About)
- static/ (styles.css)
- requirements.txt

Setup
-----
1) Create and activate a virtual environment:
   python3.11 -m venv .venv
   source .venv/bin/activate

2) Install dependencies:
   pip install -r requirements.txt

3) Configure database (MySQL recommended):
   Export env variables or set them in your shell/profile:
   export MYSQL_DATABASE=littlelemon
   export MYSQL_USER=youruser
   export MYSQL_PASSWORD=yourpass
   export MYSQL_HOST=127.0.0.1
   export MYSQL_PORT=3306
   # Optional:
   export DJANGO_SECRET_KEY=change-me
   export DJANGO_DEBUG=1

   Note: If MYSQL_DATABASE and MYSQL_USER are not set, the project falls back to SQLite at db.sqlite3.

4) Run migrations and create a superuser:
   python manage.py migrate
   python manage.py createsuperuser

5) Run server:
   python manage.py runserver

Static Pages
------------
- Home: /
- About: /about/

API Endpoints
-------------
- Menu CRUD: /api/menu/
  - GET /api/menu/ (list)
  - POST /api/menu/ (create)
  - GET /api/menu/{id}/ (retrieve)
  - PUT /api/menu/{id}/ (update)
  - PATCH /api/menu/{id}/ (partial update)
  - DELETE /api/menu/{id}/ (delete)

- Bookings CRUD: /api/bookings/
  - GET /api/bookings/
  - POST /api/bookings/
  - GET /api/bookings/{id}/
  - PUT /api/bookings/{id}/
  - PATCH /api/bookings/{id}/
  - DELETE /api/bookings/{id}/

- User Registration: /api/registration/
  - POST body: { "username": "john", "email": "john@example.com", "password": "StrongPass123" }

- Authentication (JWT):
  - Obtain token: POST /api/token/ with { "username": "john", "password": "StrongPass123" }
  - Refresh token: POST /api/token/refresh/ with { "refresh": "<token>" }
  - Use the access token in Authorization header: Bearer <access-token>

Permissions
-----------
- Anonymous users: read-only access to GET endpoints.
- Authenticated users: full CRUD on menu and bookings.

Running Tests
-------------
python manage.py test

Insomnia/Postman Testing
------------------------
1) Register a user at /api/registration/
2) Obtain JWT at /api/token/
3) Add Authorization: Bearer <access-token> header to requests
4) Exercise CRUD on /api/menu/ and /api/bookings/

GitHub
------
Initialize and push the repo (replace the URL with your own):
git init
git add .
git commit -m "Initial Little Lemon DRF project"
git branch -M main
git remote add origin https://github.com/<your-username>/little-lemon-capstone.git
git push -u origin main


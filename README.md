# Django + Angular CRUD Application

Full-stack CRUD application built with Django (REST API) and Angular.
The project demonstrates a complete Create, Read, Update and Delete (CRUD) workflow using a RESTful architecture.

## Project Structure

CRUDoperations/
- backend/ : Django REST API
- frontend/ : Angular frontend application

## Features

### Backend (Django)
- RESTful API using Django REST Framework
- CRUD operations on User entity
- PostgreSQL database integration
- API endpoints for:
  - List users
  - Create user
  - Update user
  - Delete user
- CORS enabled for frontend communication

### Frontend (Angular)
- User management interface
- View all users
- Add new user
- Update existing user
- Delete user
- HTTP communication with Django REST API

## Technologies Used

### Backend
- Python
- Django 5
- Django REST Framework
- PostgreSQL
- django-cors-headers

### Frontend
- Angular
- TypeScript
- HTML
- CSS

## API Endpoints

- GET `/api/users/` → Get all users
- POST `/api/users/` → Create a new user
- GET `/api/user/{id}` → Get user by ID
- PUT `/api/user/{id}` → Update user
- DELETE `/api/user/{id}` → Delete user
- GET `/api/hello/` → Test endpoint

## How to Run the Project

### Backend
```bash
cd backend
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```
Backend runs on:
http://127.0.0.1:8000

### Frontend
```bash
cd frontend
npm install
ng serve
```
Frontend runs on:
http://localhost:4200

Author
Abir Ouelhazi

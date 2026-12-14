# Flask Auth & Posts REST API

A RESTful API built with **Flask**, **Flask-RESTful**, **Flask-SQLAlchemy**, **Flask-Migrate**, **Flask-Bcrypt**, and **Marshmallow**. It supports session-based authentication, password hashing via hybrid properties, user account management, and post CRUD operations with ownership checks.

---

## Project Structure

```text
.
├── app.py       # Flask app setup, before_request auth guard,    and RESTful resource routes
├── config.py    # SQLAlchemy and Bcrypt extension instances
├── models.py    # User and Post database models
├── schemas.py   # Marshmallow serialization and validation schemas
└── seed.py      # Database seed script (10 sample users and 10 posts)
```

## Tech Stack

Framework: Flask & Flask-RESTful

ORM & Migrations: Flask-SQLAlchemy & Flask-Migrate

Authentication & Hashing: Flask sessions & Flask-Bcrypt

Serialization & Validation: Marshmallow

Database: SQLite (sqlite:///auth.db by default)

---

## Setup & Installation

### 1.Create and activate a virtual environment

```bash
python -m venv venv
source venv/bin/activate  
```

### 2.Install dependencies

Create a requirements.txt file with the pinned versions below:

```bash
alembic==1.20.1
aniso8601==10.0.1
bcrypt==5.1.0
blinker==1.9.0
click==8.5.1
Flask==3.1.3
Flask-Bcrypt==1.0.1
Flask-Migrate==4.1.0
Flask-RESTful==0.3.10
Flask-SQLAlchemy==3.1.1
itsdangerous==2.2.0
Jinja2==3.1.6
Mako==1.4.3
MarkupSafe==3.0.4
marshmallow==4.4.0
pytz==2026.6
six==1.17.0
SQLAlchemy==2.1.10
typing_extensions==4.16.0
Werkzeug==3.1.9
```

Then install them:

```bash
pip install -r requirements.txt
```

### 3.Initialize migrations and create the database tables

```bash
flask db init
flask db migrate -m "Initial migration"
flask db upgrade
```

### 4.Seed the database (optional)

```bash
python seed.py
```

This resets existing Post and User records and populates 10 users and 10 posts.

### 5.Run the server

```bash
python app.py
```

The API runs at <http://localhost:5000> with debug=True

#### Authentication & Authorization

* Session-based auth: Logging in or signing up stores user_id in the Flask session.

* Public routes: Only /, /home (Home), /signup (Signup), and /login (Login) bypass the before_request login check. All other endpoints require an active session (401 Unauthorized if not logged in).

* Ownership checks:

    1.Users can only PATCH or DELETE their own user account (403 Forbidden otherwise).

   2.Users can only PATCH or DELETE posts they authored (403 Forbidden otherwise).

#### Data Models & Schemas

##### User (users table)

* id: Integer primary key

* username: String(80), unique, required

* email: String(120), unique, required

* _password_hash: String, required (managed via password_hash hybrid property setter; direct reads raise AttributeError)

* posts: One-to-many relationship to Post (cascade="all,delete-orphan")

##### Post (posts table)

* id: Integer primary key

* title: String(150), required

* content: String, required

* created_at: Date, defaults to date.today

* user_id: Integer foreign key referencing users.id (ondelete="CASCADE")

## API Endpoints

| Method | Endpoint | Auth Required | Description |
| :--- | :--- | :--- | :--- |
| `GET` | `/` or `/home` | No | Welcome message |
| `POST` | `/signup` | No | Register a new user, start session, return user |
| `POST` | `/login` | No | Authenticate with `username` and `password`, start session |
| `DELETE` | `/logout` | Yes | Clear session and log out |
| `GET` | `/me` | Yes | Get currently authenticated user |
| `GET` | `/users` | Yes | List all users |
| `GET` | `/users/<int:id>` | Yes | Get a single user by ID |
| `PATCH` | `/users/<int:id>` | Yes (owner) | Update own `username`, `email`, or `password` |
| `DELETE` | `/users/<int:id>` | Yes (owner) | Delete own account and clear session |
| `GET` | `/posts` | Yes | List all posts |
| `POST` | `/posts` | Yes | Create a new post for the logged-in user |
| `GET` | `/posts/<int:id>` | Yes | Get a single post by ID |
| `PATCH` | `/posts/<int:id>` | Yes (author) | Update own post's `title` or `content` |
| `DELETE` | `/posts/<int:id>` | Yes (author) | Delete own post |

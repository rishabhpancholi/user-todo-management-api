# FastAPI + MySQL User & Todo Management API

📌 **Objective**

This project is a User & Todo Management REST API built using FastAPI and MySQL, featuring JWT-based authentication, clean project structure, and complete CRUD operations for todos.

The API allows users to:

- Register and log in securely

- Create, read, update, and delete their own todos

- Filter and paginate todo lists

---

🛠 **Tech Stack**

- FastAPI – Backend framework

- MySQL – Relational database

- SQLAlchemy – ORM

- Alembic – Database migrations

- Pydantic – Request & response validation

- JWT (JSON Web Tokens) – Authentication

- bcrypt – Password hashing

---

🔐 **Authentication**

JWT-based authentication is implemented using OAuth2 password flow.

Auth Endpoints
Method Endpoint Description
POST /auth/signup Register a new user
POST /auth/login Login & receive JWT token

- Passwords are hashed, never stored in plain text

- JWT token is required for all todo-related routes

---

📝 **Todo Management (JWT Protected)**

| Method | Endpoint     | Description       |
| ------ | ------------ | ----------------- |
| POST   | `/todo/`     | Create a new todo |
| GET    | `/todos/`    | List user todos   |
| GET    | `/todo/{id}` | Get a single todo |
| PUT    | `/todo/{id}` | Update a todo     |
| DELETE | `/todo/{id}` | Delete a todo     |

---

🔍 **Filters & Pagination**

- Filter by status: `pending` / `completed`
- Pagination:

```bash
GET /todos?status=pending&limit=10&offset=0
```

⚠️ Users can only access their own todos.

---

🗄 **Database Schema**

Users Table

| Column     | Type             |
| ---------- | ---------------- |
| id         | INT (PK)         |
| name       | VARCHAR          |
| email      | VARCHAR (Unique) |
| password   | VARCHAR          |
| created_at | TIMESTAMP        |

Todos Table

| Column      | Type                          |
| ----------- | ----------------------------- |
| id          | INT (PK)                      |
| title       | VARCHAR                       |
| description | TEXT (nullable)               |
| status      | ENUM (`pending`, `completed`) |
| user_id     | FK → users.id                 |
| created_at  | TIMESTAMP                     |

---

⚙️ **Setup Instructions**

1️⃣ Clone Repository

```bash
git clone user-todo-management-api
cd app
```

2️⃣ Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

🔧 **Environment Variables**

Create a .env file:

```bash
MYSQL_DATABASE=
MYSQL_USER=
MYSQL_PASSWORD=
MYSQL_HOST=
MYSQL_PORT=
MYSQL_ROOT_PASSWORD=
JWT_SECRET_KEY=
```

Put your own values inside these variables

🧬 **Database Migrations (Alembic)**

Initialize Alembic

```bash
alembic init alembic
```

Create Migration

```bash
alembic revision --autogenerate -m "initial tables"
```

Apply Migration

```bash
alembic upgrade head
```

🚀 **Run the Application**

```bash
docker compose up
```

API will be available at:

```bash
http://127.0.0.1:8000
```

Swagger Docs:

```bash
http://127.0.0.1:8000/docs
```

Test all the API Endpoints at the above Swagger docs UI.

✅ **Features Implemented**

- JWT Authentication

- Secure password hashing

- User-based todo access control

- Clean architecture with services & schemas

- Alembic migrations

- Pagination & filtering

- Dockerized application with MySQL

👤 **Author**

Rishabh

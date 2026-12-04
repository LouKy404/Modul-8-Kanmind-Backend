# KanMind Backend

REST API for **KanMind**, a kanban board app. Users can register, create boards,
invite members, manage tasks with status and priority, and comment on tasks.

Built with **Django** and **Django REST Framework**.

---

## Tech Stack

- Python 3.12+
- Django 6.1
- Django REST Framework 3.18 
- django-cors-headers
- SQLite 

---

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/LouKy404/Modul-8-Kanmind-Backend.git
cd Modul-8-Kanmind-Backend
```

### 2. Create and activate a virtual environment

Windows (PowerShell):

```powershell
python -m venv env
env\Scripts\activate
```

macOS / Linux:

```bash
python3 -m venv env
source env/bin/activate
```

### 3. Install the dependencies

```bash
pip install -r requirements.txt
```

### 4. Create the database

```bash
python manage.py migrate
```

### 5. Create an admin user (optional)

```bash
python manage.py createsuperuser
```

Django asks for a username, email, full name and password.
Use your **email as username**, because users created through the API
also use their email as username.

Enter a **first and last name** as full name (e.g. `John Doe`).
The frontend builds the initials of the profile circles from the first
two words of the full name and shows an error if there is only one word.
Users created through the frontend's sign-up form are checked for this
automatically, users created with `createsuperuser` are not.

### 6. Start the server

```bash
python manage.py runserver
```

The API is now available at `http://127.0.0.1:8000/api/`
and the admin panel at `http://127.0.0.1:8000/admin/`.

---

## Connecting the Frontend

The frontend expects the API at `http://127.0.0.1:8000/api/`
(see `API_BASE_URL` in the frontend file `shared/js/config.js`).

CORS is enabled for the default Live Server port **5500**:

```python
CORS_ALLOWED_ORIGINS = [
    'http://127.0.0.1:5500',
    'http://localhost:5500',
]
```

If your frontend runs on a different port, add it to `CORS_ALLOWED_ORIGINS`
in `core/settings.py`.

### Guest login

The frontend has a guest login button. It uses the credentials from
`GUEST_LOGIN` in `shared/js/config.js`. The database is not part of the
repository, so this user has to be created once, either with the sign-up form
of the frontend or with a request to the registration endpoint:

```json
POST /api/registration/
{
    "fullname": "Guest User",
    "email": "<email from GUEST_LOGIN>",
    "password": "<password from GUEST_LOGIN>",
    "repeated_password": "<password from GUEST_LOGIN>"
}
```

---

## Authentication

Registration and login return a token. Every other request needs this header:

```
Authorization: Token <your-token>
```

Requests without a valid token return `401 Unauthorized`.

---

## API Endpoints

All endpoints start with `/api/`.

### Authentication

| Method | Endpoint | Description |
|---|---|---|
| POST | `registration/` | Create a new user and return a token |
| POST | `login/` | Log in with email and password and return a token |
| GET | `email-check/?email=<email>` | Find a user by email (used to add board members) |

### Boards

| Method | Endpoint | Description |
|---|---|---|
| GET | `boards/` | List all boards the user owns or is a member of |
| POST | `boards/` | Create a board (the logged-in user becomes the owner) |
| GET | `boards/{board_id}/` | Board details with members and tasks |
| PATCH | `boards/{board_id}/` | Change the title and/or the members |
| DELETE | `boards/{board_id}/` | Delete a board (owner only) |

### Tasks

| Method | Endpoint | Description |
|---|---|---|
| GET | `tasks/assigned-to-me/` | Tasks where the user is the assignee |
| GET | `tasks/reviewing/` | Tasks where the user is the reviewer |
| POST | `tasks/` | Create a task on a board |
| PATCH | `tasks/{task_id}/` | Update a task |
| DELETE | `tasks/{task_id}/` | Delete a task (creator or board owner only) |

### Comments

| Method | Endpoint | Description |
|---|---|---|
| GET | `tasks/{task_id}/comments/` | List the comments of a task |
| POST | `tasks/{task_id}/comments/` | Add a comment to a task |
| DELETE | `tasks/{task_id}/comments/{comment_id}/` | Delete a comment (author only) |

---

## Permissions

| Action | Allowed for |
|---|---|
| View and update a board | Owner and members |
| Delete a board | Owner |
| Create, view and update tasks | Owner and members of the board |
| Delete a task | Creator of the task or owner of the board |
| View and write comments | Owner and members of the board |
| Delete a comment | Author of the comment |

Assignee and reviewer of a task must be members of the board.
The board of an existing task cannot be changed.

### Status codes

| Code | Meaning |
|---|---|
| 200 / 201 / 204 | Success |
| 400 | Invalid data |
| 401 | Not logged in |
| 403 | Logged in, but not allowed |
| 404 | Object does not exist |
| 405 | Method not supported (e.g. `PUT`, use `PATCH` instead) |

---

## Project Structure

```
core/           Settings and main URL configuration
auth_app/       Custom user model, registration, login, email check
boards_app/     Board model and board endpoints
tasks_app/      Task and comment models and their endpoints
```

Each app keeps its API code in an `api/` folder
(`serializers.py`, `views.py`, `permissions.py`, `urls.py`).

---

## Notes

- `db.sqlite3` and the virtual environment are not part of the repository.
- `DEBUG` is enabled and the `SECRET_KEY` is a development key.
  This project is meant for local development only.

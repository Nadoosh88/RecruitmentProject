# Django Recruit

A recruitment platform built with Django, where companies post job adverts and candidates apply, track their applications, and get notified by email.

## Tech Stack

| Tool | Purpose |
|------|---------|
| [Django](https://www.djangoproject.com/) | Python web framework |
| [Pytest](https://pytest.org/) | Testing framework |
| [Celery](https://docs.celeryq.dev/) | Task scheduling |
| [Flower](https://flower.readthedocs.io/) | Task monitoring |
| [Redis](https://redis.io/) | Celery broker |

## Features

- User registration and login
- Account verification
- Password reset
- Email sending and notifications
- Create, update, delete, and list job adverts
- Apply to jobs
- Track your applications and jobs
- Reject and interview candidates

## Getting Started

### Prerequisites

- Python 3.8+
- Redis (running locally, used as the Celery broker)

### Installation

1. **Clone the repository and enter the project folder**

   ```bash
   git clone <your-repo-url>
   cd <your-project-folder>
   ```

2. **Create your environment file**

   ```bash
   cp .env.sample .env
   ```

   Then edit `.env` with your own settings.

3. **Create and activate a virtual environment**

   ```bash
   python3 -m venv venv
   source venv/bin/activate      # On Windows: venv\Scripts\activate
   ```

4. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

5. **Set up the database**

   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

6. **Start the development server**

   ```bash
   python manage.py runserver
   ```

   The app will be available at http://127.0.0.1:8000.

## Background Tasks

Make sure Redis is running, then start these in separate terminals (with the virtual environment activated).

**Celery worker**

```bash
celery -A talent_base worker --loglevel=info
```

**Flower dashboard**

```bash
celery -A talent_base flower --port=5555
```

The dashboard will be available at http://localhost:5555.

## Running Tests

With the virtual environment activated:

```bash
pytest -v -rA
```

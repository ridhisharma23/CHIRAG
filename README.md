# BattleCare

Comprehensive Health and Intelligence Remote Awareness Grid

A military-grade Soldier Health Monitoring and Risk Assessment Dashboard built with Flask, PostgreSQL, Bootstrap, and Chart.js.

## Features

- Secure authentication with Flask-Login and JWT
- Role-based access control: Admin, Commander, Medical Officer, Operator
- Soldier monitoring and profile pages
- AI-ready risk assessment architecture
- Alert management center with timelines and actions
- Mission operations center with readiness scoring
- Analytics dashboard with Chart.js visualizations
- Real-time notifications via Flask-SocketIO
- Responsive, dark-mode command center UI

## Requirements

- Python 3.12
- PostgreSQL

## Installation

1. Clone the repository and enter the project folder.
2. Create a Python virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

3. Install dependencies:

```powershell
pip install -r requirements.txt
```

4. Configure environment variables in `.env` (optional):

```powershell
setx SECRET_KEY "your-secret"
setx JWT_SECRET_KEY "your-jwt-secret"
setx DATABASE_URL "postgresql://user:pass@localhost:5432/battlecare"
```

5. Initialize the database:

```powershell
flask db init
flask db migrate -m "Initial migration"
flask db upgrade
```

6. Seed sample data:

```powershell
python -m app.utils.seed
```

7. Run the application:

```powershell
python run.py
```

## Deployment

- Use Gunicorn or uWSGI behind Nginx for production
- Set `FLASK_ENV=production` and secure environment variables
- Use SSL/TLS and PostgreSQL connection pooling
- Configure Redis or message broker for SocketIO in multi-worker deployments

## Folder Structure

- `app/` — Flask application package
- `app/models/` — data models and relationships
- `app/routes/` — page and blueprint routes
- `app/api/` — REST API endpoints
- `app/services/` — business logic and AI service placeholders
- `app/templates/` — HTML templates
- `app/static/` — CSS, JavaScript assets
- `app/forms/` — login and settings forms
- `app/utils/` — seeders, helpers
- `migrations/` — database migrations
- `tests/` — unit and integration tests

## Security Notes

- Change default secrets before production
- Use HTTPS and secure cookies
- Enable CSRF protection on form submissions
- Audit login and alert actions with `AuditLog`

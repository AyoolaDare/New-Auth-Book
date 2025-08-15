# AI-Powered Inventory Management System

This project is a comprehensive inventory management system with Gemini AI integration. It enables small to medium businesses to efficiently track, analyze, and visualize their inventory data. The system provides intelligent insights, predictive analytics, automated reorder suggestions, and a comprehensive dashboard.

## Tech Stack

- **Backend**: Python 3.11+, Flask 2.3+, Blueprints architecture, Application factory pattern
- **Database**: PostgreSQL with SQLAlchemy 2.0+, Alembic migrations
- **AI Integration**: Google Gemini AI API for analytics and insights
- **Frontend**: Jinja2 templates with Bootstrap 5, Chart.js for visualizations, Alpine.js for interactivity
- **Authentication**: Flask-Login with bcrypt password hashing, role-based access control
- **Validation**: Pydantic v2 for request/response schemas
- **Testing**: pytest with coverage, factory_boy for test data
- **Code Quality**: ruff for linting, black for formatting
- **Production**: gunicorn WSGI server, Docker containerization
- **Environment**: python-dotenv for configuration management

## Local Development Setup

1.  **Create virtual environment**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    ```

2.  **Install dependencies**
    ```bash
    make install
    ```

3.  **Set up environment variables**
    ```bash
    cp .env.example .env
    # Edit .env with your configuration
    ```

4.  **Start services (if using Docker for DB/Redis)**
    ```bash
    make docker-up
    ```

5.  **Run migrations and seed data**
    ```bash
    make migrate
    make seed
    ```

6.  **Start development server**
    ```bash
    make run
    ```

## Makefile Commands

- `make install`: Install dependencies.
- `make run`: Run the development server.
- `make test`: Run tests.
- `make lint`: Lint the code.
- `make format`: Format the code.
- `make migrate`: Run database migrations.
- `make seed`: Seed the database.
- `make docker-up`: Start Docker containers for database and Redis.
- `make docker-down`: Stop Docker containers.

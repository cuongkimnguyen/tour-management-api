# README.md

# Tour Management Web App

This project is a Tour Management web application built using FastAPI. It follows Domain-Driven Design (DDD) principles and includes JWT authentication and role-based authorization.

## Features

- User registration and login
- Role-based access control
- Tour management (create, update, list)
- Booking management (create quotes, hold seats, confirm payments)
- Swagger UI for API documentation

## Technologies Used

- Python 3.11+
- FastAPI
- SQLAlchemy 2.x
- PostgreSQL
- Pydantic v2
- JWT (python-jose)
- Bcrypt (passlib)
- Alembic for database migrations
- pytest for testing

## Project Structure

```
tourchatpro-be
├── app
│   ├── core
│   ├── domain
│   ├── application
│   ├── infrastructure
│   └── interfaces
├── migrations
├── tests
├── alembic.ini
├── pyproject.toml
├── .env.example
├── docker-compose.yml
└── Dockerfile
```

## Getting Started

1. Clone the repository:
   ```
   git clone <repository-url>
   cd tourchatpro-be
   ```

2. Create a virtual environment and activate it:
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. Install the dependencies:
   ```
   pip install -r requirements.txt
   ```

4. Set up the environment variables in a `.env` file based on `.env.example`.

5. Run the application:
   ```
   uvicorn app.main:app --reload
   ```

6. Access the Swagger UI at `http://localhost:8000/docs`.

## Running Tests

To run the tests, use:
```
pytest
```

## License

This project is licensed under the MIT License. See the LICENSE file for details.
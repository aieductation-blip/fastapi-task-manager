# fastapi-task-manager

## Description
fastapi-task-manager is a robust web API designed to manage tasks efficiently. Built with FastAPI, it leverages PostgreSQL for data persistence and JWT for secure authentication. The API follows a layered architecture, separating routes, services, and models, ensuring maintainability and scalability.

## Tech Stack
- FastAPI
- PostgreSQL
- JWT (PyJWT)
- Python
- SQLAlchemy (for ORM)
- Alembic (for migrations)
- pytest (for testing)

## Folder Structure
fastapi-task-manager/
│
├── app/
│   ├── main.py               # Application entry point
│   ├── models/               # Database models
│   ├── schemas/              # Pydantic schemas
│   ├── services/             # Business logic
│   ├── routes/               # API route handlers
│   ├── core/                 # Configuration and utilities
│   │   ├── config.py         # Environment variables and configs
│   │   ├── security.py       # JWT utilities
│   │   └── database.py       # Database connection setup
│   └── tests/                # Test suite
│       └── test_api.py       # Example tests
├── alembic/                  # Database migrations
├── .env                      # Environment variables
├── .gitignore
├── Makefile                  # Dev commands
└── requirements.txt          # Python dependencies

## How to Run Locally

1. Clone the repository:
   `git clone https://github.com/yourusername/fastapi-task-manager.git`
2. Create a virtual environment:
   `python3 -m venv env`
3. Activate the virtual environment:
   - On Unix/Linux/macOS:
     `source env/bin/activate`
   - On Windows:
     `env\Scripts\activate`
4. Install dependencies:
   `pip install -r requirements.txt`
5. Configure environment variables:
   Copy `.env.sample` to `.env` and set your database URL and secret keys.
6. Initialize the database:
   `alembic upgrade head`
7. Run the application:
   `make run`
8. Access the API at [http://localhost:8000](http://localhost:8000)

## Environment Variables

Create a `.env` file with the following variables:

- `DATABASE_URL` : Your PostgreSQL connection string (e.g., postgresql://user:password@localhost/dbname)
- `JWT_SECRET_KEY` : Secret key for JWT encoding/decoding
- `JWT_ALGORITHM` : Algorithm used for JWT (default: HS256)
- `ACCESS_TOKEN_EXPIRE_MINUTES` : Token expiry time in minutes (default: 30)

## Contributing

Contributions are welcome! Please fork the repository, create a feature branch, and submit a pull request with your improvements. Ensure all tests pass before submitting. Follow the [PEP 8](https://www.python.org/dev/peps/pep-0008/) coding style. To run tests:

`pytest`

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.
# Multi-User Polling & Voting API

A robust and scalable RESTful API built with FastAPI for creating, managing, and voting on polls in a multi-user environment. This application features user authentication using JWT, ensuring that poll management is secure and restricted to poll owners.

## Features

-   **User Management**: Secure user registration and login.
-   **JWT Authentication**: Endpoints are protected using JSON Web Tokens.
-   **Poll Management**:
    -   Create, retrieve, update, and delete polls.
    -   Only the owner of a poll can update or delete it.
-   **Voting System**:
    -   Users can vote on any poll's options.
    -   Each user is restricted to a single vote per poll to ensure fair results.
-   **In-Memory Database**: Utilizes Python dictionaries for lightweight, non-persistent data storage.
-   **Async Ready**: Built on FastAPI, which supports asynchronous request handling.

## Technologies Used

-   **Backend**: Python
-   **Framework**: FastAPI
-   **Server**: Uvicorn
-   **Data Validation**: Pydantic
-   **Authentication**: python-jose for JWT, Passlib with bcrypt for password hashing.

## Project Structure

The project is organized into logical modules to separate concerns, making it clean and maintainable.

```
/
├── app/
│   ├── __init__.py
│   ├── database.py         # In-memory data stores
│   ├── dependencies.py     # FastAPI dependencies (e.g., get_current_user)
│   ├── main.py             # FastAPI app instance and router inclusion
│   ├── routers/
│   │   ├── __init__.py
│   │   ├── polls.py        # Poll-related API endpoints
│   │   └── users.py        # User registration and login endpoints
│   ├── schemas/
│   │   ├── __init__.py
│   │   ├── poll.py         # Pydantic models for polls
│   │   └── user.py         # Pydantic models for users
│   ├── services/
│   │   ├── __init__.py
│   │   ├── poll_service.py # Business logic for polls
│   │   └── user_service.py # Business logic for users
│   └── security.py         # Password hashing and JWT handling
│
├── requirements.txt        # Project dependencies
└── README.md               # This file
```

## Setup and Installation

Follow these steps to get the project up and running on your local machine.

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/Multi-User-Real-Time-Polling-Voting-API.git
cd Multi-User-Real-Time-Polling-Voting-API
```

### 2. Create and Activate a Virtual Environment

It is highly recommended to use a virtual environment to manage project-specific dependencies.

-   **Windows**:
    ```bash
    python -m venv venv
    .\venv\Scripts\activate
    ```

-   **macOS / Linux**:
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```

### 3. Install Dependencies

Install all the required packages using the `requirements.txt` file.

```bash
pip install -r requirements.txt
```

## Running the Application

Once the setup is complete, you can run the application using Uvicorn, a lightning-fast ASGI server.

```bash
uvicorn app.main:app --reload
```

-   `app.main:app` tells Uvicorn to look for the `app` object inside the `app/main.py` file.
-   `--reload` enables hot-reloading, which automatically restarts the server whenever you make changes to the code.

The API will be available at `http://127.0.0.1:8000`.

## Interactive API Documentation

FastAPI automatically generates interactive API documentation. Once the server is running, you can access it at:

-   **Swagger UI**: `http://127.0.0.1:8000/docs`
-   **ReDoc**: `http://127.0.0.1:8000/redoc`

You can use this interface to interact with all the API endpoints, test them, and see the request/response models.

---
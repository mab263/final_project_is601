# 🔢 IS601 Final Project – Calculation Management Application

## 🛠️ Project Overview

This project is a full-stack web application built with **FastAPI, SQLAlchemy, and PostgreSQL**. It provides secure user authentication and a calculation management system implementing all five BREAD operations (Browse, Read, Edit, Add, Delete).

The application includes an interactive front-end dashboard, user-specific calculation history, a calculation statistics and reporting feature, operation filtering, automated testing, Docker containerization, and a CI/CD pipeline using GitHub Actions.

## 🖥️ Technologies Used

- Python
- FastAPI
- SQLAlchemy
- PostgreSQL 17
- Pydantic
- JWT Authentication
- Password Hashing
- HTML, CSS, and JavaScript
- Pytest
- Playwright
- Docker and Docker Compose
- GitHub Actions
- Docker Hub
- Trivy Security Scanner

## ✨ Application Features

### 1. User Authentication

- User registration and login.
- Secure password hashing and verification.
- JWT generation and verification.
- Protected API endpoints.
- Authenticated user identification.
- Client-side form validation.
- Logout functionality.

### 2. Calculation Management (BREAD)

The application implements all five calculation management operations:

1. **Browse:** Retrieve and display the authenticated user's saved calculations.
2. **Read:** View the details of an individual calculation.
3. **Edit:** Update an existing calculation.
4. **Add:** Create and save a new calculation.
5. **Delete:** Remove an existing calculation.

Supported mathematical operations:

- Addition
- Subtraction
- Multiplication
- Division

Calculations are associated with individual users to prevent users from accessing or modifying another user's records.

### 3. Calculation Statistics and Reporting Dashboard (REPORT/HISTORY FEATURE)

The application includes a statistics dashboard that provides an overview of a user's calculation activity.

The dashboard displays:

- Total number of saved calculations.
- Average of the first input number.
- Average of the second input number.
- Average calculation result.

Statistics automatically refresh when calculations are added, edited, or deleted.

The dashboard also handles empty calculation histories by displaying appropriate default values.

### 4. Calculation History Operation Filter (EXTRA FEATURES)

An additional front-end enhancement allows users to filter their calculation history by operation.

Available filters:

- All operations
- Addition
- Subtraction
- Multiplication
- Division

The filter updates the displayed calculation history without requiring a separate page or backend request. It also displays an appropriate message when no calculations match the selected operation.

### 5. Front-End Dashboard

The dashboard provides:

- Calculation entry form.
- Saved calculations table.
- Read, Edit, and Delete actions.
- Calculation details.
- Calculation statistics.
- Operation filtering

🚀 Running the Application with Docker

1. Clone the Repository

git clone https://github.com/mab263/final_project_is601.git
cd final_project_is601

2. Build and Start the Application

Build and start the Docker containers:

docker compose up --build -d

Check container status:

docker compose ps

The web application and PostgreSQL database should start successfully.

3. Access the Application

Open your browser and navigate to:

Application: http://localhost:8000

FastAPI interactive API documentation: http://localhost:8000/docs

4. Stop the Application

docker compose down

To also remove the database volume and its stored data:

docker compose down -v

Note: The second command permanently removes the database volume and its data.

🗄️ Database Configuration

The application uses PostgreSQL to store user accounts and calculations.

For local development outside Docker, configure the database connection:

export DATABASE_URL="postgresql://YOUR_USERNAME@127.0.0.1:5432/fastapi_db"

Create the application database if it does not already exist:

createdb fastapi_db

For automated integration testing, use a separate test database:

export TEST_DATABASE_URL="postgresql://YOUR_USERNAME@127.0.0.1:5432/fastapi_test"

Create the test database:

createdb fastapi_test

Keep the development and test databases separate.

🧪 Running Automated Tests

The project uses Pytest for automated testing and Playwright for browser-based end-to-end testing.

1. Install Dependencies

pip install -r requirements.txt

2. Install Playwright Chromium

playwright install chromium

3. Run the Complete Test Suite

pytest -v

4. Run Only End-to-End Tests

pytest tests/e2e/test_e2e.py -v

Test Coverage

The automated tests cover:

API functionality.

User registration and authentication.

JWT-protected endpoints.

Calculation BREAD operations.

User-specific calculation access.

Input validation and error handling.

Calculation statistics and averages.

Empty calculation histories.

Front-end functionality.

Operation filtering.

Playwright browser interactions.

Final verified test results:

501 tests passed

100% Python application code coverage

The test suite includes unit tests, integration tests, and Playwright end-to-end tests.

⚙️ GitHub Actions CI/CD

GitHub Actions automates testing, Docker image building, security scanning, and deployment.

The workflow:

Checks out the repository.

Sets up Python.

Starts a PostgreSQL service.

Installs project dependencies.

Installs Playwright Chromium.

Runs the automated test suite.

Builds the Docker image.

Checks the installed setuptools version.

Scans the Docker image using Trivy.

Pushes the image to Docker Hub.

The Docker deployment runs after successful testing and security scanning when changes are pushed to the main branch.

The workflow publishes two image tags:

latest

Git commit SHA

🐳 Docker Hub Repository

Docker Hub – mab263/final_project_is601

Pull the latest image:

docker pull mab263/final_project_is601:latest

🗂️ GitHub Repository

GitHub Repository – final_project_is601

📌 Final Project Status

User registration and authentication implemented.

JWT-protected calculation endpoints implemented.

All five BREAD operations implemented.

User-specific calculation management implemented.

Calculation statistics and reporting dashboard completed.

Calculation history operation filtering implemented.

Front-end integration completed.

Client-side validation implemented.

501 automated tests passing.

100% Python application code coverage.

GitHub Actions CI/CD pipeline successful.

Docker image successfully built, scanned, and published to Docker Hub.

📝 Project Reflection

Throughout this project, I developed a better understanding of how backend services, databases, authentication, and front-end functionality work together in a full-stack application.

One of the most important parts of the project was implementing secure, user-specific calculation management. Using FastAPI, SQLAlchemy, and JWT authentication helped me understand how to protect application endpoints and ensure that users can only access their own records.

I also expanded the application by developing a calculation statistics dashboard and an operation filter for calculation history. These features helped me practice retrieving and processing database information, integrating API responses into the front end, and improving the overall user experience.

Testing and debugging were significant parts of the development process. Using Pytest, integration testing, and Playwright allowed me to identify issues, verify application behavior, and improve reliability. I also gained experience configuring Docker, PostgreSQL, GitHub Actions, and Docker Hub to automate testing and deployment.

Overall, this project strengthened my skills in Python, API development, database management, front-end integration, automated testing, and CI/CD. It also gave me practical experience developing and deploying a complete web application.
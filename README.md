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
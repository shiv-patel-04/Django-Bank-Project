# Django Bank Management System

A web-based Bank Management System developed using Python and Django with a MySQL database.

## Technologies Used

- Python
- Django
- MySQL
- HTML
- CSS
- JavaScript

## Database

This project uses **MySQL** as its database to store and manage account information.

Database name: `django_bank`

## Features

- User Registration
- User Login and Authentication
- Bank Account Management
- Deposit Money
- Withdraw Money
- Check Account Balance
- Custom Admin Dashboard

## Project Setup

1. Clone this repository:

   ```bash
   git clone https://github.com/shiv-patel-04/Django-Bank-Project.git
   ```

2. Open the project folder:

   ```bash
   cd Django-Bank-Project
   ```

3. Create and activate a virtual environment.

4. Install dependencies:

   ```bash
   pip install django==5.2 mysqlclient python-dotenv
   ```

5. Create a `.env` file in the project root and configure your own MySQL credentials and Django Secret Key.

6. Create the MySQL database:

   ```sql
   CREATE DATABASE django_bank;
   ```

7. Apply migrations:

   ```bash
   python manage.py migrate
   ```

8. Run the development server:

   ```bash
   python manage.py runserver
   ```

9. Open in your browser:

   `http://127.0.0.1:8000/`

## Developer

Developed as a Python and Django learning project.

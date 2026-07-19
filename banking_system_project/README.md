# 🏦 Banking Management System

A full-stack banking web application developed using **Django, Python, HTML, CSS, Bootstrap, and Database Management**.

The system helps manage customers, bank accounts, transactions, loans, EMI payments, and user roles through an interactive dashboard.

---

# 🚀 Features

## Authentication Module

* User registration
* Login and logout
* Secure password authentication
* User profile management
* Email verification status tracking

---

# 👥 User Role Management

The system supports different user roles:

### Admin

* Manage complete banking system
* Manage users
* Monitor transactions

### Manager

* Approve customer requests
* Manage loans
* Monitor banking activities

### Teller

* Handle deposits and withdrawals
* Manage customer transactions

### Customer

* View profile
* Manage accounts
* Check transactions
* Apply for loans

---

# 💳 Account Management

Features:

* Create bank accounts
* View account details
* Manage account balance
* Account type management
* Customer-account relationship

Supported accounts:

* Savings Account
* Current Account

---

# 💰 Transaction Management

Features:

* Deposit money
* Withdraw money
* Transfer money
* Transaction history
* Transaction tracking

---

# 🏠 Loan Management

Features:

* Apply for loans
* Loan approval/rejection
* Loan details
* EMI calculation
* Repayment tracking
* Loan status management

---

# 📊 Dashboard

Dashboard provides:

* Total customers
* Total accounts
* Total balance
* Total transactions
* Loan statistics
* Banking overview

---

# 👤 Profile Management

Features:

* User profile view
* Profile image upload
* Phone number
* Address details
* User role display
* Email verification status

---

# 🛠 Technologies Used

## Backend

* Python
* Django Framework

## Frontend

* HTML5
* CSS3
* Bootstrap
* JavaScript

## Database

* SQLite / MySQL

## Tools

* VS Code
* Django ORM
* Git

---

# 🗄 Database Design

Main Entities:

* User
* UserProfile
* Customer
* Account
* Transaction
* Loan
* LoanPayment

Relationships:

```
User
 |
 | One-to-One
 |
UserProfile
 |
 | One-to-One
 |
Customer
 |
 | One-to-Many
 |
Account
 |
 | One-to-Many
 |
Transaction


Customer
 |
 | One-to-Many
 |
Loan
 |
 | One-to-Many
 |
LoanPayment
```

---

# 📂 Project Structure

```
Banking_system_project/

│
├── Banking_app/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── forms.py
│   └── templates/
│
├── static/
│
├── media/
│
├── manage.py
│
└── requirements.txt
```

---

# ⚙ Installation & Setup

Clone project:

```
git clone <repository-url>
```

Create virtual environment:

```
python -m venv venv
```

Activate environment:

Windows:

```
venv\Scripts\activate
```

Install dependencies:

```
pip install -r requirements.txt
```

Run migrations:

```
python manage.py makemigrations

python manage.py migrate
```

Create admin user:

```
python manage.py createsuperuser
```

Run server:

```
python manage.py runserver
```

Open:

```
http://127.0.0.1:8000/
```

---

# Future Enhancements

* Online money transfer
* Payment gateway integration
* SMS notifications
* Email OTP verification
* AI-based fraud detection
* Banking analytics dashboard

---

# Developer

**Supriya Shinde**

AI & Data Science Student

Project: Banking Management System

```
```

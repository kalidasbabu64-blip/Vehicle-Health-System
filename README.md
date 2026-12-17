# 🚗 Vehicle Health & Service Reminder System

A web-based vehicle management application developed using **Python and Django**.

This application helps users manage their vehicles, maintain service history, track important vehicle documents, and receive reminders for upcoming services, insurance expiry, and pollution certificate expiry.

## 📸 Project Screenshots

### Login Page
![Login Page](screenshots/login.png)

### Dashboard
![Dashboard](screenshots/dashboard.png)

### My Vehicles
![My Vehicles](screenshots/vehicles.png)

### Service History
![Service History](screenshots/services.png)

### Reminders
![Reminders](screenshots/reminders.png)

---

## ✨ Features

- User Registration and Login
- Add, View, Edit and Delete Vehicles
- Vehicle Service Management
- Service History Tracking
- Automatic Next Service Reminders
- Insurance Expiry Reminders
- Pollution Certificate Expiry Reminders
- Email Notifications
- Dashboard with Reminder Statistics
- Reminder Status Management
- Daily Automated Email Notifications

## 🛠 Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend Programming |
| Django | Web Framework |
| HTML5 | Frontend Structure |
| CSS3 | Frontend Styling |
| MySQL | Database |
| Gmail SMTP | Email Notifications |
| Git & GitHub | Version Control |
| Windows Task Scheduler | Task Automation |

## 📂 Project Modules

1. Accounts Management
2. Vehicle Management
3. Service Management
4. Reminder Management
5. Email Notification System
6. Dashboard Management

---

## ⚙️ Installation and Setup

### 1. Prerequisites

Install the following software before starting:

- Python
- MySQL Server
- Git
- MySQL Workbench (optional)

### 2. Clone the Repository

```bash
git clone https://github.com/kalidasbabu64-blip/Vehicle-Health-System.git
```

### 3. Navigate to Project Folder

```bash
cd Vehicle-Health-System
```

### 4. Create Virtual Environment

```bash
python -m venv .env
```

### 5. Activate Virtual Environment

For Windows PowerShell:

```powershell
.\.env\Scripts\Activate.ps1
```

### 6. Install Dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 7. Configure Environment Variables

Create a copy of `.env.example` and name it `email.env`.

Windows PowerShell:

```powershell
Copy-Item .env.example email.env
```

Open `email.env` and configure your actual values:

- DJANGO_SECRET_KEY
- DEBUG
- ALLOWED_HOSTS
- DB_NAME
- DB_USER
- DB_PASSWORD
- DB_HOST
- DB_PORT
- EMAIL_HOST_USER
- EMAIL_HOST_PASSWORD

**Important:** Never upload `email.env` or real passwords to GitHub.

Generate a secure Django secret key using:

```powershell
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Copy the generated key into `email.env`.

### 8. Configure MySQL Database

Open MySQL Workbench or MySQL Command Line.

Create the database:

```sql
CREATE DATABASE vehicle_health_db
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;
```

Configure the database credentials in `email.env`.

Make sure the database port matches your MySQL server configuration.

### 9. Run Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 10. Create Superuser (Optional)

```bash
python manage.py createsuperuser
```

### 11. Start Django Development Server

```bash
python manage.py runserver
```

Open your browser:

http://127.0.0.1:8000/

---

## 🔐 Security

- Environment variables are used for sensitive configuration.
- Actual credentials are excluded from the Git repository.
- `.env.example` provides a sample configuration.
- Production security settings are configured conditionally.

**Note:** The application is currently configured for local development. Additional production deployment configuration is required before public hosting.

## 📁 Repository Structure

```text
Vehicle-Health-System/
│
├── accounts/
├── vehicles/
├── services/
├── reminders/
├── config/
├── templates/
├── screenshots/
│   ├── login.png
│   ├── dashboard.png
│   ├── vehicles.png
│   ├── services.png
│   └── reminders.png
│
├── .env.example
├── .gitignore
├── manage.py
├── requirements.txt
└── README.md
```

## 👨‍💻 Developer

**Project:** Vehicle Health & Service Reminder System

**Backend:** Python & Django

**Database:** MySQL

**Source Code:** [GitHub Repository](https://github.com/kalidasbabu64-blip/Vehicle-Health-System)

---

## 📄 License

This project is developed for learning and portfolio purposes.
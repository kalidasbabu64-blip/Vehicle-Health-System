# Vehicle Health & Service Reminder System

A web-based vehicle management application developed using Python and Django.

This system helps users manage their vehicles, track service history, and receive automatic reminders for upcoming vehicle services, insurance expiry, and pollution certificate expiry.
## Features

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
## Technologies Used

- **Backend:** Python, Django
- **Frontend:** HTML, CSS
- **Database:** MySQL
- **Email Service:** Gmail SMTP
- **Version Control:** Git and GitHub
- **Task Automation:** Windows Task Scheduler

## Project Modules

1. Accounts Management
2. Vehicle Management
3. Service Management
4. Reminder Management
5. Email Notification System
6. Dashboard Management

## Installation and Setup

### 1. Clone the Repository

git clone https://github.com/kalidasbabu64-blip/Vehicle-Health-System.git

### 2. Navigate to Project Folder

cd Vehicle-Health-System

### 3. Create Virtual Environment

python -m venv .env

### 4. Activate Virtual Environment

.env\Scripts\activate

### 5. Install Dependencies

pip install -r requirements.txt

### 6. Configure MySQL Database

Create a MySQL database named:

vehicle_health_db

### 7. Run Migrations

python manage.py migrate

### 8. Start Django Server

python manage.py runserver

Open in browser:

http://127.0.0.1:8000/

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

@echo off

cd /d C:\Users\kalid\OneDrive\Desktop\VehicleHealthSystem

call .env\Scripts\activate.bat

python manage.py send_due_reminders


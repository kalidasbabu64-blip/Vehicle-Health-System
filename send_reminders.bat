
@echo off

cd /d "C:\Users\kalid\OneDrive\Desktop\VehicleHealthSystem"

"C:\Users\kalid\OneDrive\Desktop\VehicleHealthSystem\.env\Scripts\python.exe" manage.py send_due_reminders >> "C:\Users\kalid\OneDrive\Desktop\VehicleHealthSystem\reminder_task.log" 2>&1

exit /b %ERRORLEVEL%

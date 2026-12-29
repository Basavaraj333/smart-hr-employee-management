# Smart HR & Employee Management System

A Django starter application for employee records, departments, attendance, leave workflows, payroll records, dashboards, CSV exports and a read-only REST API.

## Requirements
- Python 3.11+
- pip
- SQLite (included with Python) for the easiest local setup
- Optional: PostgreSQL for a production-like database

## Windows setup (PowerShell)
1. Extract the ZIP and open the `smart_hr_employee_management` folder in VS Code.
2. Open Terminal in that folder.
3. Create a virtual environment:
   ```powershell
   py -3.11 -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```
   If activation is blocked, run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` and activate again.
4. Install packages:
   ```powershell
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```
5. Copy `.env.example` to `.env`. The defaults use SQLite and console email; change `SECRET_KEY` before deployment.
6. Create database tables:
   ```powershell
   python manage.py makemigrations accounts employees attendance leave_management payroll
   python manage.py migrate
   ```
7. Create sample users and records:
   ```powershell
   python scripts/seed_demo_data.py
   ```
8. Start the server:
   ```powershell
   python manage.py runserver
   ```
9. Open http://127.0.0.1:8000/ and log in.

## Demo accounts
| Role | Username | Password |
|---|---|---|
| Admin | admin | Admin@12345 |
| HR | hr | Hr@12345 |
| Employee | employee | Employee@12345 |

Change these passwords for any shared environment. Demo data is synthetic.

## Main pages
- `/dashboard/` role-aware dashboard
- `/employees/` employee management (Admin/HR)
- `/departments/` departments (Admin/HR)
- `/attendance/` attendance (employee sees own records; HR/Admin can add)
- `/leave/` leave requests (employee sees own; HR/Admin can review)
- `/payroll/` payroll and payslips (employee sees own; HR/Admin can add)
- `/reports/workforce.csv` workforce CSV export (Admin/HR)
- `/api/employees/` authenticated read-only employee API
- `/admin/` Django admin site

## Tests and checks
```powershell
python manage.py check
python manage.py test
```
Run these after every change. The project includes Django's test framework; add business-rule and permission tests before production use.

## PostgreSQL (optional)
Install a PostgreSQL driver (`pip install "psycopg[binary]"`), create a database/user, then fill `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST`, and `DB_PORT` in `.env`. If `DB_NAME` is blank, SQLite is used.

## Email
Default email backend prints messages in the runserver terminal. For real SMTP, configure the relevant Django email settings in `config/settings.py` and keep credentials in environment variables.

## Security and production notes
This is an educational MVP, not a production HR/payroll system. Before deployment: use HTTPS, a strong secret key, `DEBUG=False`, secure cookie settings, a production database, backups, real SMTP credentials, robust audit logging, pagination, rate limiting, and comprehensive automated permission tests. Review payroll access, privacy obligations, leave rules, and employee data retention with the organization. Do not use real employee or salary data in a demo.

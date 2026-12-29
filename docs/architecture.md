# Architecture and data notes

Django project with separate apps:
- accounts: user role profile and role-check decorator
- employees: departments and employee records
- attendance: one attendance row per employee/date
- leave_management: leave requests and decision fields
- payroll: monthly payroll records and access-controlled payslip view
- reports: workforce CSV export

Relationships: User 1—1 UserProfile; User 1—0/1 Employee; Department 1—many Employees; Employee 1—many Attendance, LeaveRequest and PayrollRecord rows.

The app uses Django ORM and server-side ModelForms. The employee REST endpoint is authenticated and read-only. SQLite is the default for local development; PostgreSQL can be configured through environment variables.

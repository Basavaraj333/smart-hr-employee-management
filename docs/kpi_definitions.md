# KPI definitions

- Employee profile completeness = non-empty required profile fields / total required profile fields × 100.
- Duplicate employee rate = duplicate employee identifiers or emails / total employee records × 100. Database uniqueness constraints prevent exact duplicate IDs/emails.
- Attendance coverage = employees with an attendance record in the selected period / active employees × 100.
- Attendance accuracy = matching report rows / independently verified source rows × 100.
- Leave turnaround = average decision timestamp minus request creation timestamp. This MVP stores creation and decision user but does not yet persist a decision timestamp; add it before reporting this KPI.
- Pending leave count = number of requests with status PENDING.
- Payroll completeness = payroll records with all required salary components / expected employee-period records × 100.
- Payslip generation success = successfully rendered payslip views / payslip requests × 100.
- Email success rate requires delivery-provider callbacks; console backend only confirms local message output.
- Dashboard response time should be benchmarked with a documented dataset and environment.
- Automated permission pass rate = passing permission tests / total permission tests × 100. Add a dedicated test suite before production.

# Healthcare Patient Management System

This project is a **SQL Server-based Healthcare Patient Management System** designed to manage patient records, appointments, and treatment history. It demonstrates database design, T-SQL development, performance optimization, and backup/recovery practices. The project also includes a Python reporting script to generate summary reports and CSV exports.

---

## Project Structure

```
Healthcare-Patient-Management/
│
├── README.md
├── SQL/
│   ├── 01_Create_Database.sql
│   ├── 02_Create_Tables.sql
│   ├── 03_Insert_Sample_Data.sql
│   ├── 04_Stored_Procedures.sql
│   ├── 05_Triggers.sql
│   └── 06_Backup_Restore.sql
├── Python/
│   └── patient_reporting.py
└── .gitignore
```

---

## Features

- **Patient Management:** Stores patient information including demographics, contact details, and medical history.
- **Doctor & Appointment Management:** Tracks doctors, schedules, and patient appointments.
- **Treatment Tracking:** Records treatments, procedures, and associated costs.
- **Database Automation:** Uses stored procedures for adding patients and scheduling appointments.
- **Triggers:** Logs appointment insertions to ensure operational awareness.
- **Query Optimization:** Implements indexes, partitioning, and execution plan analysis for high-performance queries.
- **Data Integrity & Backup:** Provides backup and recovery scripts to maintain security and reliability.
- **Reporting:** Python script generates summary reports of appointments and treatments, exportable as CSV.

---

## Technology Stack

- **Database:** Microsoft SQL Server
- **Scripting & Reporting:** Python (pandas, pyodbc)
- **Visualization (Optional):** Power BI, Tableau
- **Cloud (Optional):** AWS S3, Azure SQL for extended deployment

---

## Setup Instructions

1. **Clone the repository:**
```
git clone <YOUR_GITHUB_REPO_URL>
cd Healthcare-Patient-Management
```

2. **Run SQL scripts in the following order:**
   1. `01_Create_Database.sql` – Creates the HealthcareDB database.
   2. `02_Create_Tables.sql` – Creates all necessary tables.
   3. `03_Insert_Sample_Data.sql` – Inserts sample patient, doctor, appointment, and treatment data.
   4. `04_Stored_Procedures.sql` – Adds stored procedures for patient and appointment management.
   5. `05_Triggers.sql` – Adds triggers for appointment logging.
   6. `06_Backup_Restore.sql` – Contains backup and restore scripts.

3. **Run the Python reporting script:**
```
cd Python
python patient_reporting.py
```
   - This will generate a CSV report named `appointment_report.csv` with patient, doctor, appointment, and treatment details.

---

## Key SQL Concepts Demonstrated

- **Database Design:** Normalized tables for patients, doctors, appointments, and treatments.
- **T-SQL:** Stored procedures, triggers, and complex queries.
- **Performance Optimization:** Indexing and query plan optimization.
- **Data Integrity:** Foreign key constraints, triggers, and backups.
- **Reporting:** Python integration for automated report generation.

---

## Sample Queries

- **List all appointments with patient and doctor names:**
```sql
SELECT p.FirstName + ' ' + p.LastName AS PatientName,
       d.FirstName + ' ' + d.LastName AS DoctorName,
       a.AppointmentDate,
       t.TreatmentDescription,
       t.Cost
FROM Appointments a
JOIN Patients p ON a.PatientID = p.PatientID
JOIN Doctors d ON a.DoctorID = d.DoctorID
LEFT JOIN Treatments t ON a.AppointmentID = t.AppointmentID
ORDER BY a.AppointmentDate;
```

- **Add a new patient using stored procedure:**
```sql
EXEC AddPatient @FirstName='Michael', @LastName='Jordan', @DOB='1985-02-17', @Gender='Male', @Phone='555-123-4567', @Email='michael.jordan@example.com';
```

- **Schedule a new appointment:**
```sql
EXEC ScheduleAppointment @PatientID=3, @DoctorID=1, @AppointmentDate='2026-01-25 09:00', @Notes='Initial Consultation';
```

---

## Future Enhancements

- Integrate with a web-based front-end for easier access.
- Add user authentication and role-based access for doctors, nurses, and admin.
- Implement advanced reporting and analytics using Power BI or Tableau.
- Add automated email reminders for appointments.

---

## License

This project is open-source and available under the MIT License.

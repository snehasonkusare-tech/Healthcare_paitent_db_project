# This file contains all SQL scripts and Python script for the Healthcare Patient Management System project.
# You can save each SQL block in separate .sql files as per project structure and upload to GitHub.

# SQL: 01_Create_Database.sql
create_database_sql = """
CREATE DATABASE HealthcareDB;
GO
USE HealthcareDB;
GO
"""

# SQL: 02_Create_Tables.sql
create_tables_sql = """
CREATE TABLE Patients (
    PatientID INT IDENTITY(1,1) PRIMARY KEY,
    FirstName NVARCHAR(50),
    LastName NVARCHAR(50),
    DOB DATE,
    Gender NVARCHAR(10),
    Phone NVARCHAR(15),
    Email NVARCHAR(50)
);

CREATE TABLE Doctors (
    DoctorID INT IDENTITY(1,1) PRIMARY KEY,
    FirstName NVARCHAR(50),
    LastName NVARCHAR(50),
    Specialty NVARCHAR(50),
    Phone NVARCHAR(15)
);

CREATE TABLE Appointments (
    AppointmentID INT IDENTITY(1,1) PRIMARY KEY,
    PatientID INT FOREIGN KEY REFERENCES Patients(PatientID),
    DoctorID INT FOREIGN KEY REFERENCES Doctors(DoctorID),
    AppointmentDate DATETIME,
    Notes NVARCHAR(500)
);

CREATE TABLE Treatments (
    TreatmentID INT IDENTITY(1,1) PRIMARY KEY,
    AppointmentID INT FOREIGN KEY REFERENCES Appointments(AppointmentID),
    TreatmentDescription NVARCHAR(500),
    Cost DECIMAL(10,2)
);
"""

# SQL: 03_Insert_Sample_Data.sql
insert_data_sql = """
INSERT INTO Patients (FirstName, LastName, DOB, Gender, Phone, Email)
VALUES ('John', 'Doe', '1980-05-15', 'Male', '123-456-7890', 'john.doe@example.com'),
       ('Jane', 'Smith', '1990-07-22', 'Female', '234-567-8901', 'jane.smith@example.com');

INSERT INTO Doctors (FirstName, LastName, Specialty, Phone)
VALUES ('Alice', 'Brown', 'Cardiology', '345-678-9012'),
       ('Bob', 'Green', 'Neurology', '456-789-0123');

INSERT INTO Appointments (PatientID, DoctorID, AppointmentDate, Notes)
VALUES (1, 1, '2026-01-20 10:00', 'Regular checkup'),
       (2, 2, '2026-01-21 14:00', 'Follow-up visit');

INSERT INTO Treatments (AppointmentID, TreatmentDescription, Cost)
VALUES (1, 'Blood Test', 200.00),
       (2, 'MRI Scan', 1500.00);
"""

# SQL: 04_Stored_Procedures.sql
stored_procedures_sql = """
CREATE PROCEDURE AddPatient
    @FirstName NVARCHAR(50),
    @LastName NVARCHAR(50),
    @DOB DATE,
    @Gender NVARCHAR(10),
    @Phone NVARCHAR(15),
    @Email NVARCHAR(50)
AS
BEGIN
    INSERT INTO Patients (FirstName, LastName, DOB, Gender, Phone, Email)
    VALUES (@FirstName, @LastName, @DOB, @Gender, @Phone, @Email);
END;
GO

CREATE PROCEDURE ScheduleAppointment
    @PatientID INT,
    @DoctorID INT,
    @AppointmentDate DATETIME,
    @Notes NVARCHAR(500)
AS
BEGIN
    INSERT INTO Appointments (PatientID, DoctorID, AppointmentDate, Notes)
    VALUES (@PatientID, @DoctorID, @AppointmentDate, @Notes);
END;
GO
"""

# SQL: 05_Triggers.sql
triggers_sql = """
CREATE TRIGGER trg_AfterAppointmentInsert
ON Appointments
AFTER INSERT
AS
BEGIN
    PRINT 'New appointment scheduled successfully!';
END;
GO
"""

# SQL: 06_Backup_Restore.sql
backup_restore_sql = """
BACKUP DATABASE HealthcareDB
TO DISK = 'C:\\SQLBackups\\HealthcareDB.bak'
WITH FORMAT, INIT, NAME = 'HealthcareDB-Full Backup';
GO

-- Restore example
-- RESTORE DATABASE HealthcareDB
-- FROM DISK = 'C:\\SQLBackups\\HealthcareDB.bak'
-- WITH REPLACE;
-- GO
"""

# Python Reporting Script: patient_reporting.py
python_reporting = """
import pyodbc
import pandas as pd

conn = pyodbc.connect(
    'Driver={SQL Server};'
    'Server=localhost;'
    'Database=HealthcareDB;'
    'Trusted_Connection=yes;'
)

query = '''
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
'''

df = pd.read_sql(query, conn)
print(df)
df.to_csv('appointment_report.csv', index=False)
"""

print("All project code files are ready. Save each SQL and Python script as separate files for GitHub upload.")
# SQL Server to PostgreSQL Database Migration Project

## 📌 Project Overview

This project is designed to migrate data from **Microsoft SQL Server to PostgreSQL** using Python.

The main objective of this project is to automate the database migration process, extract data from SQL Server, perform data transformation, remove duplicate records, and load the cleaned data into PostgreSQL.

It also includes logging and data validation to ensure accurate and reliable data migration.

## 🎯 Project Objectives

- Connect Python with Microsoft SQL Server.
- Extract data from SQL Server tables.
- Transform and clean extracted data.
- Identify and remove duplicate records.
- Load data into PostgreSQL.
- Validate source and target database records.
- Maintain logs for monitoring migration activities.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | ETL Development |
| Microsoft SQL Server | Source Database |
| PostgreSQL | Target Database |
| SQLAlchemy | Database Connectivity |
| PyODBC | SQL Server Connection |
| Psycopg2 | PostgreSQL Connection |
| Pandas | Data Processing |
| Logging | Error and Process Monitoring |
| Git & GitHub | Version Control |

## 📂 Project Structure

```text
database_maigration/
│
├── config.py
├── connection.py
├── extract.py
├── load.py
├── validation.py
├── logger_config.py
├── main.py
├── requirements.txt
│
└── logs/
    └── migration.log
```

## ⚙️ Project Workflow

1. **Extract:** Connect to SQL Server and extract employee records.
2. **Transform:** Clean data and remove duplicate records.
3. **Load:** Insert the processed data into PostgreSQL.
4. **Validate:** Compare source and target records.
5. **Logging:** Store migration details and errors in log files.

## 🔄 ETL Architecture

```text
Microsoft SQL Server
         |
         ▼
      Extract
         |
         ▼
     Transform
         |
         ▼
   Data Cleaning
         |
         ▼
      Load
         |
         ▼
     PostgreSQL
         |
         ▼
     Validation
         |
         ▼
   Migration Logs
```

## 🚀 How to Run the Project

### 1. Clone the Repository

```bash
git clone https://github.com/garadnikhil596-oss/database_maigration.git
```

### 2. Navigate to Project Directory

```bash
cd database_maigration
```

### 3. Create Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate Virtual Environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 6. Configure Database Connections

Update your SQL Server and PostgreSQL connection details in the configuration file.

**Note:** Keep database passwords and credentials secure. Do not upload sensitive credentials to GitHub.

### 7. Run the Project

```bash
python main.py
```

## ✅ Key Features

- Automated database migration.
- SQL Server to PostgreSQL connectivity.
- Data extraction and transformation.
- Duplicate record detection.
- Data loading into PostgreSQL.
- Source-to-target data validation.
- Logging and error handling.

## 👨‍💻 Developer

**Nikhil Dnyaneshwar Garad**

Computer Science Student | Python Developer | Aspiring Data Engineer

GitHub: https://github.com/garadnikhil596-oss

## 📌 Conclusion

This project demonstrates practical knowledge of Python, SQL, PostgreSQL, ETL processes, database connectivity, data validation, and logging.

It is developed as a hands-on project to understand real-world database migration and data engineering workflows.

# API Monitoring & Logging System

A simple Python project that demonstrates how to fetch data from an API, handle request errors, retry failed requests, log program activity, and save data into a CSV file.

---

# Features

- Fetch data from public API
- Retry failed requests automatically
- Handle request errors safely
- Log all activities into a log file
- Save API data into CSV format
- Timeout protection for requests

---

# Technologies Used

- Python
- Requests
- Pandas
- Logging

---

# Project Structure

```bash
06-logging-project/
│
├── data/
│   └── raw_data.csv
│
├── logs/
│   └── log.txt
│
├── main.py
└── README.md
```

---

# API Used

```bash
https://jsonplaceholder.typicode.com/users
```

---

# How It Works

```text
Start Program
↓
Fetch API Data
↓
Success?
├── YES → Save CSV → Log Success
└── NO → Retry Request → Log Error
↓
Program Finished
```

---

# Example Log Output

```text
2026-05-27 10:00:01 - INFO - Fetched 10 records successfully Status Code: 200
2026-05-27 10:00:05 - ERROR - retrying request 1/3... Failed: [ConnectionError]
```

---

# Installation

Clone the repository:

```bash
git clone https://github.com/your-username/your-repository.git
```

Install dependencies:

```bash
pip install requests pandas
```

---

# Run The Program

```bash
python main.py
```

---

# Learning Objectives

This project helps practice:

- API requests using Requests
- Error handling with try-except
- Retry mechanisms
- Logging system in Python
- Data processing using Pandas
- Saving data into CSV

---

# Future Improvements

- Add separate error log file
- Add JSON export support
- Add scheduling automation
- Add database integration
- Add ETL pipeline structure

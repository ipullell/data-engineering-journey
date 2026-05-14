# API to CSV Pipeline

This project is part of my Data Engineering learning journey.

## Project Overview

This project demonstrates a simple ETL (Extract, Transform, Load) pipeline using Python.

The program:
1. Fetches user data from a public REST API
2. Transforms and filters important fields
3. Converts the data into a pandas DataFrame
4. Saves the cleaned data into a CSV file

---

## Technologies Used

- Python
- requests
- pandas

---

## API Source

JSONPlaceholder API:

https://jsonplaceholder.typicode.com/users

---

## Features

- Fetch data from REST API
- Handle API response status codes
- Parse nested JSON data
- Filter selected user information
- Convert JSON data into pandas DataFrame
- Export cleaned data to CSV

---

## Data Extracted

The program extracts:
- Name
- Email
- City

---

## Example Output

| name | email | city |
|---|---|---|
| Leanne Graham | Sincere@april.biz | Gwenborough |

---

## Project Structure

04-api-to-csv/
│
├── main.py
├── data_users.csv
└── README.md

---

## ETL Workflow

Extract:
- Fetch data from API

Transform:
- Filter important fields from nested JSON

Load:
- Save cleaned data into CSV file

---

## Concepts Learned

- REST API requests
- JSON parsing
- Nested dictionary access
- Data transformation
- pandas DataFrame
- CSV export
- Basic ETL pipeline

---

## How to Run

Install dependencies:

```bash
pip install pandas requests
# Brewery Data Cleaning Pipeline

This project demonstrates a simple ETL pipeline using Python and Pandas.

The program extracts brewery data from a public API, stores raw JSON data, transforms selected fields into a clean tabular format, exports the cleaned dataset into CSV format, and performs basic data analysis using Pandas.

---

# Features

* Extract data from API using `requests`
* Save raw API response as JSON
* Transform and clean selected brewery data
* Create Pandas DataFrames
* Export cleaned dataset to CSV
* Perform basic aggregation and analysis
* Detect missing values

---

# Technologies Used

* Python
* Requests
* Pandas
* JSON

---

# Project Structure

```txt id="2v9mqt"
05-data-cleaning/
│
├── raw_breweries.json
├── clean_breweries.csv
├── main.py
├── requirements.txt
└── README.md
```

---

# ETL Workflow

```txt id="f4x8kp"
Extract
↓
Fetch brewery data from API

Transform
↓
Select useful fields and structure the dataset

Load
↓
Export cleaned data into CSV format

Analysis
↓
Perform aggregation and missing value analysis
```

---

# Dataset Source

Data fetched from:

[Open Brewery DB API](https://www.openbrewerydb.org/?utm_source=chatgpt.com)

API Endpoint:

```txt id="m8q3vn"
https://api.openbrewerydb.org/v1/breweries
```

---

# Selected Fields

The project extracts the following fields from the API response:

```python id="v1r7kw"
{
    "id",
    "name",
    "brewery_type",
    "city",
    "state",
    "country"
}
```

---

# Analysis Performed

The project performs several basic aggregations using Pandas:

* Brewery type counts
* Top cities with most breweries
* Top states with most breweries
* Country counts
* Total row count
* Missing value detection

Example:

```python id="t5m2qx"
print(df['brewery_type'].value_counts())

print(df['city'].value_counts().head())

print(df.isnull().sum())
```

---

# How to Run

Install dependencies:

```bash id="w9q4tr"
pip install -r requirements.txt
```

Run the pipeline:

```bash id="j6x1pv"
python main.py
```

---

# Example Output

```txt id="r2m8yk"
================= ANALYSIS =================

brewery_type
micro        30
brewpub      10
large         7

city
Bend         3
Portland     2
Denver       2

Total Rows:  50

Missing Values:
website_url    8
state          0
```

---

# Learning Goals

This project helps practice:

* API extraction
* JSON parsing
* Data transformation
* Data cleaning
* Pandas DataFrames
* Aggregation analysis
* Missing value handling
* ETL workflow fundamentals
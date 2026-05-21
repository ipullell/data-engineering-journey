# Food Dataset Analysis

This project demonstrates a simple ELT (Extract, Load, Transform) pipeline using Python and Pandas.

The program fetches meal data from a public API, saves the raw JSON response, transforms selected fields into a clean dataset, exports the data into CSV format, and performs basic data analysis using Pandas.

---

# Features

* Fetch data from API using `requests`
* Save raw API response as JSON
* Transform and clean selected meal data
* Create a Pandas DataFrame
* Export cleaned dataset to CSV
* Perform simple data analysis

---

# Technologies Used

* Python
* Requests
* Pandas
* JSON

---

# Project Structure

```txt
04-pandas-basic/
│
├── raw_data.json
├── meals_clean.csv
├── main.py
├── requirements.txt
└── README.md
```

---

# Workflow

```txt
Extract  -> Fetch meal data from API
Load     -> Save raw JSON data
Transform -> Clean and structure data
Analysis -> Analyze data using Pandas
```

---

# Dataset Source

The data is fetched from:

[TheMealDB API](https://www.themealdb.com/api.php?utm_source=chatgpt.com)

---

# Example Analysis

The project performs simple analysis such as:

* Display first 5 rows of data
* Count total meals
* Count meal categories

Example:

```python
print(df.head())

print(df['ID'].count())

print(df['Meals_Category'].value_counts())
```

---

# How to Run

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the project:

```bash
python main.py
```

---

# Example Output

```txt
------ Successfully save raw data to raw_data.json ------

------ Successfully save cleaned data to meals_clean.csv ------

Amount Meals Menu: 25

Meals_Category
Seafood      8
Dessert      5
Chicken      3
```

---

# Learning Goals

This project helps practice:

* Working with APIs
* JSON parsing
* Data transformation
* Using Pandas DataFrames
* CSV export
* Basic data analysis
* Simple ELT workflow
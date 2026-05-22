import requests
import pandas as pd
import json
import sys

url = "https://api.openbrewerydb.org/v1/breweries"

# ================= EXTRACT =================

print("\n================= EXTRACT =================\n")
print("Connecting to API to continue...")
try:
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    data = response.json()
    print("Data received from API successfully")
except requests.exceptions.RequestException as e:
    print(f"API fetch failed: {e}")
except ValueError:
    print("Failed to parse data: Response is not valid JSON\n")
    print("-" * 45)
    sys.exit(1)

# ================= LOAD RAW DATA =================
def load_raw():
    print("Exporting raw data to JSON file...")
    try:
        with open("raw_breweries.json", "w") as file:
            json.dump(data, file, indent=4)
            print("Successfully saved raw data to raw_breweries.json")
    except TypeError:
        print("Serialization failed: Data format is not JSON compatible\n")
        print("-" * 45)
        sys.exit(1)
# ================= TRANSFORM =================
data_clean = []

def transform():
    print("\n================= TRANSFORM =================\n")
    print("Processing data transformations...")
    data_clean.clear()
    for raw in data:
        clean_data = {
            "id" : raw['id'],
            "name" : raw['name'],
            "brewery_type" : raw['brewery_type'],
            "city" : raw['city'],
            "state" : raw['state'],
            "country" : raw['country'],
            "website_url" : raw['website_url']
        }
        data_clean.append(clean_data)
    print("Data transformation completed successfully")

# ================= LOAD CLEAN DATA =================

def load():
    print("\n================= LOAD =================\n")
    df = pd.DataFrame(data_clean)
    print("Loading cleaned data into final destination...\n")
    df.to_csv("clean_breweries.csv", index=False)
    print("-" * 120)
    print(df.head())
    print("-" * 120)
    print("\nETL Pipeline executed successfully! All data loaded.")


# ================= ANALYSIS AGGREGATION =================
def aggregation():
    print("\n================= ANALYSIS =================\n")
    df = pd.DataFrame(data_clean)
    print("Analyzing data...\n")
    print(df['brewery_type'].value_counts().to_string())
    print(df['city'].value_counts().head().to_string())
    print(df['state'].value_counts().head().to_string())
    print(df['country'].value_counts().to_string())
    print("Total Rows: ", df['id'].count())
    print("Missing Values: ", df.isnull().sum().to_string())

# ================= RUN A PROGRAM =================
load_raw()
transform()
load()
aggregation()
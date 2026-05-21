# =================== FOOD DATASET ANALYSIS ===================
import requests 
import pandas as pd
import json

# =================== EXTRACT ===================
url = "https://www.themealdb.com/api/json/v1/1/search.php?s="

try:    
    response = requests.get(url)
    data = response.json()
except Exception as e:
    print(f"Failed to access the API. Error: {e}\n")
    exit()

# =================== SAVE RAW DATA ===================
with open("raw_data.json", "w") as file:
    json.dump(data, file, indent=4)
print("------ Successfully saved raw data to raw_data.json ------\n")

# =================== TRANSFORM ===================
meals_transform = []

for raw in data['meals']:
    clean = {
        "ID" : raw["idMeal"],
        "Meals_Name" : raw["strMeal"],
        "Meals_Category" : raw["strCategory"],
        "Meals_Country" : raw["strArea"]
    }
    meals_transform.append(clean)

df = pd.DataFrame(meals_transform)

# =================== LOAD ===================
df.to_csv("meals_clean.csv", index=False)
print("------ Successfully saved cleaned data to meals_clean.csv ------")

# =================== ANALYSIS ===================
print(df.head())
print("Total Meals:", df['ID'].count())
print("Meal Categories:", df['Meals_Category'].value_counts())
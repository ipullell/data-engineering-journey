import pandas as pd
import requests

# extract data from API
url = "https://jsonplaceholder.typicode.com/users"
response = requests.get(url)

if response.status_code == 200:
    data = response.json()

    # create an empty list to hold clean data
    data_clean = []

    # Enter filtered data into a dictionary using a for loop
    for x in data:
        users = {
            "name": x["name"],
            "email": x["email"],
            "city": x["address"]["city"]
        }
        data_clean.append(users)

    # save to csv
    df = pd.DataFrame(data_clean)
    print("---Display sample data and enter data into the data_users.csv file---")
    print(df.head())
    df.to_csv("data_users.csv", index=False) 
    print("---Data successfully entered into data_users.csv file---")
else: 
    print(f"Failed to retrieved data status code: {response.status_code}")
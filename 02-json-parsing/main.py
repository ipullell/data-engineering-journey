import json
import requests

url = "https://jsonplaceholder.typicode.com/users"

response = requests.get(url)
data = response.json() 

if response.status_code == 200:

    # Loop through all users and display selected information
    for x in data:
        print(f"Name:  {x['name']}")
        print(f"Email: {x['email']}")
        print(f"Kota:  {x['address']['city']}")
        print("-" * 45)
else:
    print(f"Failed to fetch data. Status code: {response.status_code}")
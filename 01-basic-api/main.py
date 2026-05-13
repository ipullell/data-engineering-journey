import json
import requests

url = "https://jsonplaceholder.typicode.com/users"

response = requests.get(url) # the process of taking using the URL above
status = response.status_code # create a function that will tell the status code of the API
data = response.json() # retrieve and change data in JSON format so that it can be read by Python

# tidy up data in json format
data_clean = json.dumps(data, indent=4)

print("- Step 1: Fetching data using api...")
if 100 <= status < 200 :
    print(f"The request was accepted by the server and processing is continuing, Status code: {status}")
elif 200 <= status < 300:
    print(f"Data retrieved successfully, Status code: {status}")
elif 300  <= status < 400 :
    print(f"The client must perform additional actions or change addresses to complete the request, Status code: {status}")
elif 400 <= status < 500 :
    print(f"The error occurred on the user/client application side (wrong data sent or wrong access), Status code: {status}")
elif 500 <= status < 600:
    print(f"An error occurred on the server side, Status code: {status}")

print("-" * 45)
print("- Step 2: Display data in json format")
print(data_clean)
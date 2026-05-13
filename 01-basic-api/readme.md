# Day 01 - Basic API Fetching

## Objective
Learn how to fetch data from a public REST API using Python.

---

## What I Learned
- Using the `requests` library
- Understanding HTTP status codes
- Converting API responses into JSON
- Formatting JSON data for readability

---

## Technologies Used
- Python
- requests
- json

---

## Workflow

```text
Request API → Receive Response → Check Status → Convert JSON → Display Data
```

---

## Code Explanation

### Import Libraries

```python
import json
import requests
```

- `requests` is used to send HTTP requests to APIs.
- `json` is used to format JSON data for better readability.

---

### API Endpoint

```python
url = "https://jsonplaceholder.typicode.com/users"
```

This URL contains user data from a public testing API.

---

### Send Request

```python
response = requests.get(url)
```

Sends a GET request to the API server.

---

### Get Status Code

```python
status_code = response.status_code
```

Checks whether the request was successful.

---

### Convert JSON Data

```python
data = response.json()
```

Converts API response data into a Python object.

---

## Example Output

```json
[
  {
    "id": 1,
    "name": "Leanne Graham"
  }
]
```
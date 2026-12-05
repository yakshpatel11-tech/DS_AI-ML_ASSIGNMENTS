"""
 Task 4: get_json function to call the JSONPlaceholder API
"""
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


def get_json(path, params=None):
    response = requests.get(BASE_URL + path, params=params, timeout=10)

    if response.status_code == 200:
        return response.json()

    raise RuntimeError("Request failed with status code " + str(response.status_code))


print(get_json("/todos/1"))

try:
    print(get_json("/todos/9999"))
except RuntimeError as e:
    print("Error:", e)





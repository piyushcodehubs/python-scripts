import requests

url = "https://dogapi.dog/api/v2/breeds"

response = requests.get(url=url)

data = response.json()
# print(data['links']['self'])
print(data)

import requests
from datetime import datetime
import os
from dotenv import load_dotenv

load_dotenv()

USER_ID = os.getenv("USER_ID")
TOKEN = os.getenv("TOKEN")
GRAPH_ID = os.getenv("GRAPH_ID")

pixela_endpoint = "https://pixe.la/v1/users"

user_params = {
    "token": TOKEN,
    "username": USER_ID,
    "agreeTermsOfService": "yes",
    "notMinor": "yes",
}

# response = requests.post(url=pixela_endpoint, json=user_params)
# print(response)

graph_endpoint = f"{pixela_endpoint}/{USER_ID}/graphs"

graph_config = {
    "id": GRAPH_ID,
    "name": "Running Graph",
    "unit": "miles",
    "type": "float",
    "color": "shibafu"
}

headers = {
    "X-USER-TOKEN": TOKEN
}

# response = requests.post(url=graph_endpoint, json=graph_config, headers=headers)
# print(response.text)

post_pixel_endpoint = f"https://pixe.la/v1/users/{USER_ID}/graphs/{GRAPH_ID}"

today = datetime.today()

pixel_config = {
    "date":today.strftime("%Y%m%d"),
    "quantity":"5.3",
}

# response = requests.post(url=post_pixel_endpoint, json=pixel_config, headers=headers)
# print(response.text)

update_pixel_endpoint = f"https://pixe.la/v1/users/{USER_ID}/graphs/{GRAPH_ID}/{today.strftime('%Y%m%d')}"

pixel_update_config = {
    "quantity": "7.26"
}

# response = requests.put(url=update_pixel_endpoint, json=pixel_update_config, headers=headers)
# print(response.text)

#Delete user pixel
delete_pixel_endpoint = f"https://pixe.la/v1/users/{USER_ID}/graphs/{GRAPH_ID}/{today.strftime('%Y%m%d')}"

response = requests.delete(url=delete_pixel_endpoint, headers=headers)
print(response.text)
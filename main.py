import config
import datetime as dt
import requests

headers = {
    "X-USER-TOKEN": config.PIXELA["token"]
}

# Create new graph
create_graph_url = f"{config.PIXELA['base_url']}/{config.PIXELA['username']}/{config.PIXELA['graph_endpoint']}"

create_graph_request_payload = {
    "id": "graph-2",
    "name": "km-tracker",
    "unit": "kilometre",
    "type": "float",
    "color": "shibafu",
    "timezone": "Eire",
    "startOnMonday": True
}

# response = requests.post(create_graph_url, json=create_graph_request_payload, headers=headers)

# Add pixel to existing graph
add_pixel_url = f"{config.PIXELA['base_url']}/{config.PIXELA['username']}/{config.PIXELA['graph_endpoint']}/{config.PIXELA["km_tracker_graph_id"]}"

add_pixel_request_payload = {
    # manual date
    # "date": "20251216",
    # default to today
    "date": dt.datetime.today().strftime("%Y%m%d"),
    "quantity": "17"
}

# response = requests.post(add_pixel_url, json=add_pixel_request_payload, headers=headers)

# Update a pixel
date_to_update = "20251216"
update_pixel_url = f"{config.PIXELA['base_url']}/{config.PIXELA['username']}/{config.PIXELA['graph_endpoint']}/{config.PIXELA["km_tracker_graph_id"]}/{date_to_update}"

subtract_pixel_request_payload = {
    "quantity": "5.01"
}

response = requests.put(update_pixel_url, json=subtract_pixel_request_payload, headers=headers)

response.raise_for_status()

print(response.status_code)
print(response.text)

# TODO: stretch - add tkinter gui for tracker updates and assign logic above to buttons/inputs

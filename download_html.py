import requests

url = "https://hmah7h6xok.execute-api.us-east-1.amazonaws.com/Prod/invoice?format=html&order_id=1033&token=dc7bbbc4c829a2a7d385a453a9b15b95bd4bfa16fd215c5aed56589c82fd4ee1"

response = requests.get(url)

with open("templates/invoice.html", "w", encoding="utf-8") as file:
    file.write(response.text)

print("HTML downloaded successfully!")
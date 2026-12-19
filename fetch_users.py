import csv
import requests

URL =  "https://jsonplaceholder.typicode.com/users"
OUTPUT_FILE = "users.csv"
response = requests.get(URL, timeout=10)

print('status code:', response.status_code)

users=response.json()

# print("Type:", type(users))
# print("How many user:", len(users))
# print("First User:", users[0])

rows = []


for user in users:
    row = {
        "name": user["name"],
        "email": user["email"],
        "city": user["address"]["city"],
        "latitude": user["address"]["geo"]["lat"],
    }
    rows.append(row)
    print(f"{row['name']} | {row['email']} | {row['city']} | {row['latitude']}")
    
with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as f:
        writer= csv.DictWriter(f, fieldnames=["name", "email", "city", "latitude"])
        writer.writeheader()
        writer.writerows(rows)    
        
print(f"Saved {len(rows)} users to {OUTPUT_FILE}")  
    
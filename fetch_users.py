import sys
import csv
import requests

URL =  "https://jsonplaceholder.typicode.com/users"
OUTPUT_FILE = "users.csv"
try:
    response=requests.get(URL, timeout=10)
    response.raise_for_status()
    users=response.json()
    
except requests.exceptions.Timeout:
    print("Error: the server took too long to respond.")
    sys.exit(1)
except requests.exceptions.ConnectionError:
    print("Error: could not connect. Check your internet connection.")
    sys.exit(1)
except requests.exceptions.HTTPError as e:
    print(f"Error: server returned {response.status_code}: {e}")
    sys.exit(1)
except ValueError:
    print("Error: the response was not valid JSON.")
    sys.exit(1)

print("status code:", response.status_code)

# print("Type:", type(users))
# print("How many user:", len(users))
# print("First User:", users[0])

rows = []


for user in users:
    try:
        row = {
            "name": user["name"],
            "email": user["email"],
            "city": user["address"]["city"],
            "latitude": user["address"]["geo"]["lat"],
        }
    except KeyError as e:
        print(f"Skipping a user with missing field: {e}")
        continue
    rows.append(row)
    print(f"{row['name']} | {row['email']} | {row['city']} | {row['latitude']}") 
       
with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as f:
        writer= csv.DictWriter(f, fieldnames=["name", "email", "city", "latitude"])
        writer.writeheader()
        writer.writerows(rows)    
        
print(f"Saved {len(rows)} users to {OUTPUT_FILE}")  
    
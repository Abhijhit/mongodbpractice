import pymongo

# Establish connection
con = pymongo.MongoClient("mongodb://localhost:27017/")

# Create database and collection
db = con["Hospital"]
col = db["Patient_info"]

# 1. Insert 5 patient documents
col.insert_many([
    {"Patient_ID": 1, "Name": "Rahul", "Disease": "Diabetes", "Bill_Amount": 30000, "Age": 45},
    {"Patient_ID": 2, "Name": "Amit", "Disease": "Fever", "Bill_Amount": 15000, "Age": 25},
    {"Patient_ID": 3, "Name": "Priya", "Disease": "Diabetes", "Bill_Amount": 50000, "Age": 40},
    {"Patient_ID": 4, "Name": "Sneha", "Disease": "Malaria", "Bill_Amount": 25000, "Age": 30},
    {"Patient_ID": 5, "Name": "Anita", "Disease": "Cancer", "Bill_Amount": 60000, "Age": 50}
])
print("5 Patient records inserted")

# 2. Find patients having bill amount between 20000 and 50000
print("Patients having bill between 20000 and 50000:")
for x in col.find({"Bill_Amount": {"$gte": 20000, "$lte": 50000}}):
    print(x)

# 3. Update disease of patient named Rahul
col.update_one(
    {"Name": "Rahul"},
    {"$set": {"Disease": "Fever"}}
)
print("Disease updated")

# 4. Display top 5 patients according to bill amount
print("Top 5 patients:")
for x in col.find().sort("Bill_Amount", -1).limit(5):
    print(x)

# 5. Display patient having highest bill amount
print("Patient having highest bill:")
print(col.find_one(sort=[("Bill_Amount", -1)]))

# 6. Find all patients suffering from Diabetes
print("Patients suffering from Diabetes:")
for x in col.find({"Disease": "Diabetes"}):
    print(x)

# 7. Sort patients in descending order of bill amount
print("Patients sorted by bill amount:")
for x in col.find().sort("Bill_Amount", -1):
    print(x)

# Close connection
con.close()
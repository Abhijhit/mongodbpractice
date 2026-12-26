import pymongo

# Establish connection
con = pymongo.MongoClient("mongodb://localhost:27017/")

# Create database and collection
db = con["Company"]
col = db["Employee_info"]

# 1. Insert 5 employee documents
col.insert_many([
    {"Emp_ID": 1, "Name": "Anita", "Department": "IT", "Sal": 45000, "Experience": 3},
    {"Emp_ID": 2, "Name": "Rahul", "Department": "HR", "Sal": 30000, "Experience": 2},
    {"Emp_ID": 3, "Name": "Amit", "Department": "Sales", "Sal": 60000, "Experience": 5},
    {"Emp_ID": 4, "Name": "Priya", "Department": "HR", "Sal": 40000, "Experience": 4},
    {"Emp_ID": 5, "Name": "Sneha", "Department": "IT", "Sal": 50000, "Experience": 6}
])
print("5 Employee records inserted")

# 2. Find employees having salary between 30000 and 50000
print("Employees having salary between 30000 and 50000:")
for x in col.find({"Sal": {"$gte": 30000, "$lte": 50000}}):
    print(x)

# 3. Update department of employee named Anita
col.update_one(
    {"Name": "Anita"},
    {"$set": {"Department": "HR"}}
)
print("Department updated")

# 4. Display top 3 employees according to salary
print("Top 3 employees:")
for x in col.find().sort("Sal", -1).limit(3):
    print(x)

# 5. Find employee having highest salary
print("Employee having highest salary:")
print(col.find_one(sort=[("Sal", -1)]))

# 6. Find all employees from HR department
print("Employees from HR department:")
for x in col.find({"Department": "HR"}):
    print(x)

# 7. Sort employees in descending order of salary
print("Employees sorted by salary:")
for x in col.find().sort("Sal", -1):
    print(x)

# Close connection
con.close()
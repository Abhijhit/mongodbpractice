import pymongo

# Establish connection
con = pymongo.MongoClient("mongodb://localhost:27017/")

# Create database and collection
db = con["Company"]
col = db["Employee"]

# a) Insert 5 documents
col.insert_many([
    {"Id": 123, "Name": "Atul", "Department": "Marketing",
     "Salary": 10000, "Age": 25, "Mobile": 9876543210, "City": "Pune"},

    {"Id": 124, "Name": "Rahul", "Department": "IT",
     "Salary": 15000, "Age": 28, "Mobile": 9876543211, "City": "Mumbai"},

    {"Id": 125, "Name": "Amit", "Department": "Marketing",
     "Salary": 8000, "Age": 30, "Mobile": 9876543212, "City": "Pune"},

    {"Id": 126, "Name": "Priya", "Department": "HR",
     "Salary": 12000, "Age": 24, "Mobile": 9876543213, "City": "Nashik"},

    {"Id": 127, "Name": "Sneha", "Department": "Marketing",
     "Salary": 9000, "Age": 27, "Mobile": 9876543214, "City": "Satara"}
])

print("5 Employee records inserted")
 
# b) Display employees having salary between 5000 and 10000
print("Employees having salary between 5000 and 10000:")
for x in col.find({"Salary": {"$gte": 5000, "$lte": 10000}}):
    print(x)

# c) Display employees in reverse order of age
print("Employees in reverse order of age:")
for x in col.find().sort("Age", -1):
    print(x)

# d) Delete employee whose Id is 123
col.delete_one({"Id": 123})
print("Employee with Id 123 deleted")

# e) Display Marketing employees having salary less than 12000
print("Marketing employees having salary less than 12000:")
for x in col.find({
    "Department": "Marketing",
    "Salary": {"$lt": 12000}
}):
    print(x)

# f) Update mobile number of employee named Atul
col.update_one(
    {"Name": "Atul"},
    {"$set": {"Mobile": 9999999999}}
)
print("Mobile number updated")

# g) Display all documents
print("All Employee records:")
for x in col.find():
    print(x)

# Close connection
con.close()
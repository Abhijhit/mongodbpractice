import pymongo

# Establish connection
con = pymongo.MongoClient("mongodb://localhost:27017/")

# Create database and collection
db = con["College"]
col = db["Student"]

# i) Insert 5 documents
col.insert_many([
    {"Roll_No": 1, "Name": "Rahul", "Course": "MCA", "Marks": 85, "Grade_point": 9},
    {"Roll_No": 2, "Name": "Amit", "Course": "BCA", "Marks": 75, "Grade_point": 8},
    {"Roll_No": 3, "Name": "Priya", "Course": "MCA", "Marks": 90, "Grade_point": 10},
    {"Roll_No": 4, "Name": "Sneha", "Course": "BBA", "Marks": 80, "Grade_point": 9},
    {"Roll_No": 5, "Name": "Anita", "Course": "MCA", "Marks": 88, "Grade_point": 9}
])
print("5 Student records inserted")

# ii) Find students having marks between 80 and 90
print("Students having marks between 80 and 90:")
for x in col.find({"Marks": {"$gte": 80, "$lte": 90}}):
    print(x)

# iii) Update name of student whose roll number is 5
col.update_one(
    {"Roll_No": 5},
    {"$set": {"Name": "Abhijit"}}
)
print("Student name updated")

# iv) Display top 3 students according to grade points
print("Top 3 students:")
for x in col.find().sort("Grade_point", -1).limit(3):
    print(x)

# v) Display student having highest grade points
print("Student having highest grade points:")
print(col.find_one(sort=[("Grade_point", -1)]))

# vi) Find all students having course MCA
print("Students having MCA course:")
for x in col.find({"Course": "MCA"}):
    print(x)

# vii) Display students in descending order of marks
print("Students in descending order of marks:")
for x in col.find().sort("Marks", -1):
    print(x)

# Close connection
con.close()
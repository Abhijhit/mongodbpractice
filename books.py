import pymongo

# Establish connection
con = pymongo.MongoClient("mongodb://localhost:27017/")

# Create database and collection
db = con["Library"]
col = db["Books"]

# i) Insert 5 documents
col.insert_many([
    {"Title": "Python", "Author": "Guido", "Publisher": "BPB", "Price": 500},
    {"Title": "Java", "Author": "James", "Publisher": "Pearson", "Price": 600},
    {"Title": "C Programming", "Author": "Dennis", "Publisher": "Pearson", "Price": 400},
    {"Title": "DBMS", "Author": "Korth", "Publisher": "BPB", "Price": 450},
    {"Title": "HTML", "Author": "Tim", "Publisher": "Pearson", "Price": 300}
])
print("5 Books inserted")

# ii) Retrieve books whose publisher is Pearson
print("Books published by Pearson:")
for x in col.find({"Publisher": "Pearson"}):
    print(x)

# iii) Retrieve books whose price is between 400 and 600
print("Books having price between 400 and 600:")
for x in col.find({"Price": {"$gte": 400, "$lte": 600}}):
    print(x)

# iv) Retrieve books in descending order of price
print("Books in descending order of price:")
for x in col.find().sort("Price", -1):
    print(x)

# v) Increase price by 10% whose title is Python
col.update_one(
    {"Title": "Python"},
    {"$mul": {"Price": 1.10}}
)
print("Price increased by 10%")

# vi) Update title whose author is Guido and publisher is BPB
col.update_one(
    {"Author": "Guido", "Publisher": "BPB"},
    {"$set": {"Title": "Advanced Python"}}
)
print("Book title updated")

# vii) Delete books whose price is greater than 500
col.delete_many({"Price": {"$gt": 500}})
print("Books deleted")

# Close connection
con.close()
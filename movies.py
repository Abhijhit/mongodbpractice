import pymongo

# Establish connection
con = pymongo.MongoClient("mongodb://localhost:27017/")

# Create database and collection
db = con["Film"]
col = db["movies"]

# i) Insert 5 documents
col.insert_many([
    {"title": "Devra", "writer": "John", "year": 2024,
     "actor": "Jr NTR", "director": "R. Kapoor"},

    {"title": "Jawan", "writer": "Rahul", "year": 2023,
     "actor": "Rajnikant", "director": "Atlee"},

    {"title": "Robot", "writer": "Shankar", "year": 2010,
     "actor": "Rajnikant", "director": "Shankar"},

    {"title": "Don", "writer": "Salim", "year": 2006,
     "actor": "Amitabh", "director": "R. Kapoor"},

    {"title": "Sivaji", "writer": "Sujatha", "year": 2007,
     "actor": "Rajnikant", "director": "Shankar"}
])

print("5 Movies inserted")

# ii) Get all movies released before 2010
print("Movies released before 2010:")
for x in col.find({"year": {"$lt": 2010}}):
    print(x)

# iii) Sort movies according to director
print("Movies sorted by director:")
for x in col.find().sort("director", 1):
    print(x)

# iv) Get all movies with actor Rajnikant
print("Movies with actor Rajnikant:")
for x in col.find({"actor": "Rajnikant"}):
    print(x)

# v) Get all documents where director is R. Kapoor
print("Movies directed by R. Kapoor:")
for x in col.find({"director": "R. Kapoor"}):
    print(x)

# vi) Update writer of movie Devra
col.update_one(
    {"title": "Devra"},
    {"$set": {"writer": "Koratala Siva"}}
)
print("Writer updated")

# vii) Delete movie Devra
col.delete_one({"title": "Devra"})
print("Movie Devra deleted")

# Close connection
con.close()
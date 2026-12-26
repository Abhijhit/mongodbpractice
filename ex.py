import pymongo
con = pymongo.Mongoclient("mongodb://localhost:27017/")
db = con["company"]
col = db["Employee"]
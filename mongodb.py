import pymongo

# Establish connection
con = pymongo.MongoClient("mongodb://localhost:27017/")

# Create database and collection
db = con["College"]
col = db["Student"]

# 1. InsertOne
col.insert_one({"name": "Rahul", "age": 20})
print("One record inserted")

#2. InsertMany
col.insert_many([{"name":"swapna","age":21},{"name":"dipa","age":22}])
print("many record inserted")

#3. Find all records
print("all Records")
for x in col.find():
    print(x)
    
#4.Find one record   
print("Single Record:")
print(col.find_one({"name": "Rahul"}))

#5. update one record
col.update_one({"name":"Rahul"},{"$set":{"age":23}})
print("one record updated")

#6. update many  record
col.update_many({"age":21},{"$set":{"age":24}})
print("all record updated")

#7.delete one record
col.delete_one({"name": "Rahul"})
print("One record deleted")


# 8. DeleteMany
col.delete_many({"age": 23})
print("Multiple records deleted")

# Close connection
con.close()
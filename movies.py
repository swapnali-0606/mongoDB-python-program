import pymongo

# Establish connection
con = pymongo.MongoClient("mongodb://localhost:27017/")

# Create database and collection
db = con["movieDB"]
col = db["movies"]


col.insert_many([
    {
        "title": "Devra",
        "writer": "Arjun",
        "year": 2015,
        "actor": "Rajnikant",
        "director": "R. Kapoor"
    },
    {
        "title": "Robot",
        "writer": "Shankar",
        "year": 2010,
        "actor": "Rajnikant",
        "director": "S. Shankar"
    },
    {
        "title": "Dangal",
        "writer": "Nitesh",
        "year": 2008,
        "actor": "Aamir Khan",
        "director": "R. Kapoor"
    },
    {
        "title": "PK",
        "writer": "Rajkumar",
        "year": 2014,
        "actor": "Aamir Khan",
        "director": "Rajkumar Hirani"
    },
    {
        "title": "Sivaji",
        "writer": "Shankar",
        "year": 2007,
        "actor": "Rajnikant",
        "director": "S. Shankar"
    }
])

print("all recored inserted")

print("movies released before 2010")
for x in col.find({"year":{"$lte":2010}}):
    print(x)
    

print("sort the movie acooriding to director")
for x in col.find().sort("director",1):
    print(x)


print("get all movies with actor ranjanikant")
for x in col.find({"actor":"Rajnikant"}):
    print(x)
    
    
print("get all documents where director include r.kapoor")
for x in col.find({"director": {"$regex": "R\\. Kapoor"}}):
    print(x)


col.update_one({"title":"Devra"},{"$set":{"writer":"nitesh"}})
print("update record")

col.delete_one({"title":"Devra"})
print("deleted successfully")
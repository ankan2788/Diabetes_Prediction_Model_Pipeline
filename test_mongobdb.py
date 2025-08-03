from pymongo.mongo_client import MongoClient
from urllib.parse import quote_plus

# Your real credentials
username = "Ankan"
password = "Ankan@2788"

# Escape only the password (as requested)
escaped_password = quote_plus(password)

# ✅ Use variables inside the URI
uri = f"mongodb+srv://{username}:Ankan123@cluster0.cwbdunv.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0"

# Create a new client and connect to the server
client = MongoClient(uri)

# Ping to confirm connection
try:
    client.admin.command('ping')
    print("✅ Pinged your deployment. You successfully connected to MongoDB!")
except Exception as e:
    print("❌ Connection failed:")
    print(e)

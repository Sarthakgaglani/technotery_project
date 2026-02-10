# # from motor.motor_asyncio import AsyncIOMotorClient

# # MONGO_URL = "mongodb://localhost:27017"
# # DATABASE_NAME = "interactive_product_db"

# # # Create MongoDB client
# # client = AsyncIOMotorClient(MONGO_URL)

# # # Use the database name defined above
# # db = client[DATABASE_NAME]

# # # Collections (similar to tables in SQL)
# # users_collection = db.users
# # products_collection = db.products

# from motor.motor_asyncio import AsyncIOMotorClient

# MONGO_URL = "mongodb://localhost:27017"

# client = AsyncIOMotorClient(
#     MONGO_URL,
#     serverSelectionTimeoutMS=2000
# )

# db = client.product_db
# # users_collection = db.users
# # products_collection = db.products

from motor.motor_asyncio import AsyncIOMotorClient

MONGO_URL = "mongodb://localhost:27017"
DATABASE_NAME = "product_management"

client = AsyncIOMotorClient(MONGO_URL)
db = client[DATABASE_NAME]

users_collection = db.users
products_collection = db.products

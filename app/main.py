# # from fastapi import FastAPI
# # from fastapi.staticfiles import StaticFiles
# # from fastapi.templating import Jinja2Templates
# # from app.routers import auth, product, pages

# # app = FastAPI()

# # templates = Jinja2Templates(directory="app/templates")

# # app.include_router(auth.router)
# # app.include_router(product.router)
# # app.include_router(pages.router)

# # app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")
# # app.mount("/static", StaticFiles(directory="app/static"), name="static")
# from fastapi import FastAPI
# from app.database import db

# app = FastAPI()

# @app.get("/")
# async def root():
#     await db.command("ping")
#     return {"db": "connected"}

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from app.routers import product
from app.routers.auth import router as auth_router
from app.routers.product import router as product_router
from app.routers.pages import router as page_router
app = FastAPI()
app = FastAPI(title="Product Management App")

app.include_router(auth_router)
app.include_router(product_router)
app.include_router(page_router)

app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")
# app.mount("/static", StaticFiles(directory="app/static"), name="static")
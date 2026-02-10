from fastapi import APIRouter, Request
from fastapi.templating import Jinja2Templates
from app.database import products_collection

templates = Jinja2Templates(directory="app/templates")
router = APIRouter()

@router.get("/admin/products")
async def product_list(request: Request):
    products = await products_collection.find().to_list(100)
    return templates.TemplateResponse(
        "product_list.html",
        {"request": request, "products": products}
    )

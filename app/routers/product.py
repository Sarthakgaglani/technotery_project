from fastapi import APIRouter, Form, File, UploadFile, HTTPException
from typing import List
from bson import ObjectId
import os, shutil
from app.utils.slug import generate_slug



from app.database import products_collection
# from app.utils import generate_slug

router = APIRouter()
UPLOAD_DIR = "uploads"

os.makedirs(UPLOAD_DIR, exist_ok=True)

# ---------------- CREATE PRODUCT ----------------
@router.post("/products")
async def create_product(
    name: str = Form(...),
    description: str = Form(...),
    price: float = Form(...),
    specs: List[str] = Form([]),
    images: List[UploadFile] = File([])
):
    slug = generate_slug(name)

    existing = await products_collection.find_one({"slug": slug})
    if existing:
        raise HTTPException(400, "Product already exists")

    specifications = []
    for s in specs:
        if s and ":" in s:
            key, value = s.split(":", 1)
            specifications.append({
                "key": key.strip(),
                "value": value.strip()
            })

    image_paths = []
    for img in images:
        path = f"{UPLOAD_DIR}/{img.filename}"
        with open(path, "wb") as f:
            shutil.copyfileobj(img.file, f)
        image_paths.append(path)

    product = {
        "name": name,
        "slug": slug,
        "description": description,
        "price": price,
        "specifications": specifications,
        "images": image_paths
    }

    result = await products_collection.insert_one(product)

    return {
        "message": "Product created successfully",
        "id": str(result.inserted_id)
    }


# ---------------- UPDATE PRODUCT ----------------
@router.put("/products/{product_id}")
async def update_product(
    product_id: str,
    name: str = Form(...),
    description: str = Form(...),
    price: float = Form(...),
    specs: List[str] = Form([]),
    images: List[UploadFile] = File([])
):
    product = await products_collection.find_one({"_id": ObjectId(product_id)})
    if not product:
        raise HTTPException(404, "Product not found")

    slug = generate_slug(name)

    specifications = []
    for s in specs:
        if s and ":" in s:
            key, value = s.split(":", 1)
            specifications.append({
                "key": key.strip(),
                "value": value.strip()
            })

    image_paths = product.get("images", [])
    for img in images:
        path = f"{UPLOAD_DIR}/{img.filename}"
        with open(path, "wb") as f:
            shutil.copyfileobj(img.file, f)
        image_paths.append(path)

    await products_collection.update_one(
        {"_id": ObjectId(product_id)},
        {"$set": {
            "name": name,
            "slug": slug,
            "description": description,
            "price": price,
            "specifications": specifications,
            "images": image_paths
        }}
    )

    return {"message": "Product updated successfully"}


# ---------------- DELETE PRODUCT ----------------
@router.delete("/products/{product_id}")
async def delete_product(product_id: str):
    product = await products_collection.find_one({"_id": ObjectId(product_id)})
    if not product:
        raise HTTPException(404, "Product not found")

    for img in product.get("images", []):
        if os.path.exists(img):
            os.remove(img)

    await products_collection.delete_one({"_id": ObjectId(product_id)})

    return {"message": "Product deleted successfully"}

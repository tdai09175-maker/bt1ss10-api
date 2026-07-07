from fastapi import FastAPI, HTTPException

from database import Base, engine, SessionLocal
from model import ProductModel
from schemas import ProductCreate

app = FastAPI()

# Tạo bảng nếu chưa có
Base.metadata.create_all(bind=engine)


@app.post("/products")
def create_product(product: ProductCreate):

    db = SessionLocal()

    try:
        new_product = ProductModel(
            sku=product.sku,
            name=product.name,
            price=product.price
        )

        db.add(new_product)
        db.commit()
        db.refresh(new_product)

        return {
            "message": "Create successfully",
            "data": {
                "id": new_product.id,
                "sku": new_product.sku,
                "name": new_product.name,
                "price": new_product.price
            }
        }

    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=str(e))

    finally:
        db.close()
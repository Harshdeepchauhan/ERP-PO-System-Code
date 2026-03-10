from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import engine, SessionLocal
import models, schemas, crud
from ai_service import generate_description

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="ERP PO Management")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/vendors")
def get_vendors(db: Session = Depends(get_db)):
    return db.query(models.Vendor).all()

@app.get("/products")
def get_products(db: Session = Depends(get_db)):
    return db.query(models.Product).all()

@app.get("/purchase-orders")
def get_purchase_orders(db: Session = Depends(get_db)):
    return db.query(models.PurchaseOrder).all()

@app.post("/purchase-orders")
def create_po(po: schemas.PurchaseOrderCreate, db: Session = Depends(get_db)):
    return crud.create_purchase_order(db, po)

@app.get("/ai-description/{product_name}")
async def ai_description(product_name: str):
    return await generate_description(product_name)
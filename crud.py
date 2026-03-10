from sqlalchemy.orm import Session
from models import Vendor, Product, PurchaseOrder
from schemas import PurchaseOrderCreate

TAX_RATE = 0.05

def calculate_total(db: Session, items):
    subtotal = 0
    for item in items:
        product = db.query(Product).filter(Product.id == item.product_id).first()
        subtotal += product.unit_price * item.quantity

    tax = subtotal * TAX_RATE
    return subtotal + tax


def create_purchase_order(db: Session, po: PurchaseOrderCreate):
    total = calculate_total(db, po.items)

    new_po = PurchaseOrder(
        reference_no=po.reference_no,
        vendor_id=po.vendor_id,
        total_amount=total,
        status="Pending"
    )
    db.add(new_po)
    db.commit()
    db.refresh(new_po)

    return new_po
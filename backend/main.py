from fastapi import Depends, FastAPI
from database import session, engine
from models import Product 
import db_model
from sqlalchemy.orm import Session
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:3000"], allow_methods=["*"])

db_model.Base.metadata.create_all(bind=engine)

products :Product = [
    Product(id=1, name="Phone", description="Budget Phone", price=999, quantity=10),
    Product(id=2, name="Laptop", description="Budget Laptop", price=9999, quantity=5),
    Product(id=3, name="Tablet", description="Budget Tablet", price=4999, quantity=2)
]

def get_db():
    db = session()
    try:
        yield db
    finally:
        db.close()

def init_db():
    db = session()
    count = db.query(db_model.Product).count
    if count == 0:
        for product in products:
            db.add(db_model.Product(**product.model_dump()))
        db.commit()
        db.close()
    

init_db()

@app.get('/')
def greet():
    return "Hello"

@app.get("/products")
def getAllProducts(db : Session = Depends(get_db)):
    # db = session()
    db_products = db.query(db_model.Product).all()
    return db_products

@app.get("/products/{id}")
def get_Product_by_Id(id: int , db: Session = Depends(get_db)):
    db_product = db.query(db_model.Product).filter(db_model.Product.id == id).first()
    if db_product:
        return db_product
    return "Product not found"

@app.post("/products")
def add_product(product: Product, db: Session = Depends(get_db)):
    db.add(db_model.Product(**product.model_dump()))
    db.commit()
    return product

@app.put("/products/{id}")
def update_Product(id : int, product: Product, db : Session = Depends(get_db)):
    db_product = db.query(db_model.Product).filter(db_model.Product.id == id).first()
    if db_product:
        db_product.name = product.name
        db_product.description = product.description
        db_product.price = product.price
        db_product.quantity = product.quantity
        db.commit()
        return "Product updated"
    return "Product not found"

@app.delete("/products/{id}")
def deleteProduct(id : int, db : Session = Depends(get_db)):
    db_product = db.query(db_model.Product).filter(db_model.Product.id == id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
        return "Product deleted successfully"
    return "Product not found"
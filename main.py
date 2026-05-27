from fastapi import Depends, FastAPI
from fastapi.middleware.cors import CORSMiddleware
from models import Product
from database import SessionLocal
import database_models
from sqlalchemy.orm import session
from database import engine


app = FastAPI()
database_models.Base.metadata.create_all(bind=engine)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"]
)


@app.get("/")
def greet():
    return "Welcome to Telusko Trac"

products =products = [

  {
    "id": 1,
    "name": "Phone",
    "description": "A smartphone",
    "price": 699.99,
    "quantity": 50
  },
  {
    "id": 2,
    "name": "Laptop",
    "description": "A powerful laptop",
    "price": 999.99,
    "quantity": 30
  },
  {
    "id": 5,
    "name": "Pen",
    "description": "A blue ink pen",
    "price": 1.99,
    "quantity": 100
  },
  {
    "id": 6,
    "name": "Table",
    "description": "A wooden table",
    "price": 199.99,
    "quantity": 20
  }
]

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def init_db():
    db=SessionLocal()
    count = db.query(database_models.Product).count

    if count == 0:
      for product in products:
        db.add(database_models.Product(**product.model_dump()))
    db.commit()
init_db

@app.get("/products")
def get_all_products(db:session=Depends(get_db)):
    db_products=db.query(database_models.Product).all()
    return products


@app.get("/products/{id}")
def get_all_product_by_id(id: int, db: session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        return db_product
        
    return "product not found"

@app.post("/products")
def add_product(product: Product, db: session = Depends(get_db)):
    new_product = database_models.Product(**product.dict())
    db.commit()

    return new_product


@app.put("/products/{id}")
def update_product(id: int, product: Product, db: session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()

    if db_product:
        db_product.name = product.name
        db_product.description = product.description
        db_product.price = product.price
        db_product.quantity = product.quantity

        db.commit()
        return "product updated"
    else:
        return "No product found"

@app.delete("/products/{id}")
def delete_product(id:int , db: session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
            db.delete(db_product)
            db.commit()
    else:
     return " Product not found"



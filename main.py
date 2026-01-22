from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from models import Product
from database import session,engine
import database_model
from sqlalchemy.orm import Session



# creating an object of FastAPI
app = FastAPI() 

# to avoid CORS(Cross origin resourse sharing) errors
app.add_middleware(
    CORSMiddleware,
    allow_origins = ["http://localhost:3000"],
    allow_methods = ["*"]
)



# creating table in the database
database_model.Base.metadata.create_all(bind=engine)

products = [
    Product(id=1,name="Pen",description="Blue ink",price=30.5,quantity=23),
    Product(id=2,name="Laptop",description="Gaming laptop",price=78930.5,quantity=2),
    Product(id=3,name="Book",description="Unruled",price=55.1,quantity=3),
    Product(id=4,name="Eraser",description="White",price=10.0,quantity=50)
]

# initializing the da session  for dependency injection 
def get_db():
    db = session()
    try:
        yield db # waits for all the transaction to complete
    finally:
        db.close()



# add data to database manually
def init_db():
    db = session()
    # it returns no. of row present in the table  (SELECT COUNT(*) FROM PRODUCT) 
    count = db.query(database_model.Product).count()

    # checking if data is already present or not
    if count == 0: #if table is empty
        for prod in products:
            
            #it converts Pydantic class (model class) to database class (SQLAchemy class) and then inserts data to the table
            db.add(database_model.Product(**prod.model_dump()))   # model_dump() returns data in the form of dictionary , 
                                                                  #  ** is used to destruct it to key-value pair data  
        
        db.commit() # saving the changes

init_db()


@app.get("/")
def greet():
    return "Welcome to my page"



@app.get("/products")
def get_all_products(db: Session = Depends(get_db)):  # Depends used to inject dependency (Dependency injection)

    db_products = db.query(database_model.Product).all() # retunrs all data
    return db_products



@app.get("/products/{id}")
def get_product_by_id(id:int,db: Session = Depends(get_db)):

    db_product_one = db.query(database_model.Product).filter(database_model.Product.id == id).first()

    if db_product_one :
        return db_product_one  
            
    return "Product not found..!" 





@app.post("/products")
def  add_product(product:Product,db: Session = Depends(get_db)):

    #it converts Pydantic class (model class) to database class (SQLAchemy class) and then inserts data to the table
    db.add(database_model.Product(**product.model_dump())) # model_dump() returns data in the form of dictionary , 
                                                           #  ** is used to destruct it to key-value pair data
    db.commit() # it is compulsory to call , on any changes we make 
    return f"Product {product.id} added successfully.."



@app.put("/products/{id}")
def update_product(id:int, product:Product,db: Session = Depends(get_db)):
   
   db_prod_one = db.query(database_model.Product).filter(database_model.Product.id == id).first()

   if db_prod_one:
       db_prod_one.name = product.name
       db_prod_one.description = product.description
       db_prod_one.price = product.price
       db_prod_one.quantity = product.quantity

       db.commit()

       return f"Product {product.id} updated successfully..."
   else:    
       return "Product not found...!"
   




@app.delete("/products/{id}")
def delete_product(id:int, db: Session = Depends(get_db)):
    db_prod_one = db.query(database_model.Product).filter(database_model.Product.id == id).first()

    if db_prod_one:
        db.delete(db_prod_one)
        db.commit()
        return f"Product {id} deleted successfully..."
    else:
        return "Product not found...!"
from fastapi import FastAPI
from db import engine, Base, SessionLocal
from model.coustomer import Customer
from contoller.ingestion import insert_data

# from exceptions import CustomException
from fastapi import HTTPException


app = FastAPI()
Base.metadata.create_all(bind=engine)


@app.get("/")
def read_root():
    return {"message": "Welcome to the Customer API"}


@app.post("/api/insert")
async def insert():
    count = insert_data()
    return {"message": f"Total customers processed: {count}"}


@app.get("/api/customers")
async def get_customers(page: int = 1, limit: int = 5):
    db = SessionLocal()
    print(f"Fetching customers for page: {page} with limit: {limit}")
    customers = db.query(Customer).offset((page - 1) * limit).limit(limit).all()

    return customers


@app.get("/api/customers/{customer_id}")
async def get_customer(customer_id: str):
    print(f"Fetching customer with id: {customer_id}")
    db = SessionLocal()
    customer = db.query(Customer).filter(Customer.customer_id == customer_id).first()

    print(f"Customer found: {customer}")
    if not customer:
        raise HTTPException(
            status_code=404, detail=f"Customer with id {customer_id} not found"
        )
    return customer

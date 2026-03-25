import requests
from db import SessionLocal
from model.coustomer import Customer

FLASK_APP_URL = "http://mock-server:5000/api/customers"
print(f"Fetching data from {FLASK_APP_URL}")


def insert_data():
    db = SessionLocal()
    page = 1
    total_processed = 0
    while True:
        res = requests.get(f"{FLASK_APP_URL}?page={page}&limit=5")
        data = res.json()
        customers = data["data"]
        if not customers:
            break
        for customer in customers:
            exiting = (
                db.query(Customer)
                .filter_by(customer_id=customer["customer_id"])
                .first()
            )
            if exiting:
                for key, value in customer.items():
                    setattr(exiting, key, value)
            else:
                db.add(Customer(**customer))

            total_processed += 1
            page += 1
            db.close()
    print(f"Total customers processed: {total_processed}")
    return total_processed

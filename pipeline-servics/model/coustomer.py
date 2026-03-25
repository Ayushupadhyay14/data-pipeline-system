from sqlalchemy import Column, String, Date, DECIMAL, TIMESTAMP, Text
from db import Base


class Customer(Base):
    __tablename__ = "customers"

    customer_id = Column(String, primary_key=True)
    first_name = Column(String, nullable=False)
    last_name = Column(String, nullable=False)
    email = Column(String, nullable=False)
    phone = Column(String)
    address = Column(Text)
    date_of_birth = Column(Date)
    account_balance = Column(DECIMAL)
    created_at = Column(TIMESTAMP)
    # updated_at = Column(TIMESTAMP)

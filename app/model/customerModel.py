from pydantic import BaseModel
from typing import Optional

class Customer(BaseModel):
    customerID: Optional[str] = None
    customerNumber: Optional[int] = None
    customerName: Optional[str] = None
    contactLastName: Optional[str] = None
    contactFirstName: Optional[str] = None
    phone: Optional[str] = None
    contactTitle: Optional[str] = None
    address: Optional[str] = None
    city: Optional[str] = None
    state: Optional[str] = None
    region: Optional[str] = None
    postalCode: Optional[str] = None
    country: Optional[str] = None
    fax: Optional[str] = None
    creditLimit: Optional[int] = None

    model_config = {
        "extra": "ignore"
    }

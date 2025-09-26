from fastapi import APIRouter, HTTPException
from fastapi.responses import HTMLResponse
from typing import List
import os

from app.model.customerModel import Customer
from app.service.service import CustomerService

router = APIRouter()

def _get_service():
    service = CustomerService()
    return service

@router.get("/page")
def get_customer_page():
    customer_html_path = "./frontend/customer.html"
    if not os.path.exists(customer_html_path):
        raise HTTPException(status_code=404, detail="customer.html not found")
    with open(customer_html_path, "r", encoding="utf-8") as f:
        return HTMLResponse(content=f.read())
    
@router.get("/api", response_model=List[Customer])
def get_all_customers():
    return _get_service().get_all_customers()

@router.get("/{customer_id}", response_model=Customer)
def get_customer(customer_id: str):
    customer = _get_service().get_customer(customer_id)
    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")
    return customer

@router.post("/", response_model=Customer)
def create_customer(customer: Customer):
    return _get_service().create_customer(customer)

@router.put("/{customer_id}", response_model=Customer)
def update_customer(customer_id: str, customer: Customer):
    updated = _get_service().update_customer(customer_id, customer)
    if not updated:
        raise HTTPException(status_code=404, detail="Customer not found")
    return updated

@router.delete("/{customer_id}")
def delete_customer(customer_id: str):
    deleted = _get_service().delete_customer(customer_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Customer not found")
    return {"message": "Customer deleted successfully"}

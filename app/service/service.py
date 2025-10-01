from typing import List, Optional
from app.model.customerModel import Customer
from app.repository.repository import CustomerRepository

class CustomerService:
    def __init__(self, database: str = "managecustomer"):
        self.repo = CustomerRepository(database=database)

    def get_all_customers(self) -> List[Customer]:
        return self.repo.get_all()

    def get_customer(self, customer_id: str) -> Optional[Customer]:
        return self.repo.get_by_id(customer_id)

    def create_customer(self, customer: Customer) -> Customer:
        return self.repo.create(customer)

    def update_customer(self, customer_id: str, customer: Customer) -> Optional[Customer]:
        return self.repo.update(customer_id, customer)

    def delete_customer(self, customer_id: str) -> bool:
        return self.repo.delete(customer_id)

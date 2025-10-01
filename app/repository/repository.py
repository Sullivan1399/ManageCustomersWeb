from typing import List, Optional
from app.model.customerModel import Customer
from app.database import Neo4JSingleton

class CustomerRepository:
    def __init__(self, database: str = "managecustomer"):
        self.database = database
        try:
            self.driver = Neo4JSingleton().get_driver()
        except Exception as e:
            self.driver = None
            raise Exception("Neo4j driver chưa được khởi tạo. Vui lòng đăng nhập qua /auth trước. Chi tiết: " + str(e))

    def _record_to_customer(self, record) -> Customer:
        data = record.data() if hasattr(record, "data") else dict(record)
        
        values = list(data.values())
        if len(values) == 1:
            node = values[0]
            try:
                props = dict(node)
            except Exception:
                props = node if isinstance(node, dict) else {}
        else:
            props = data

        # # convert types nếu cần
        # if "creditLimit" in props and props["creditLimit"] is not None:
        #     try:
        #         props["creditLimit"] = int(props["creditLimit"])
        #     except Exception:
        #         pass
        # if "customerNumber" in props and props["customerNumber"] is not None:
        #     try:
        #         props["customerNumber"] = int(props["customerNumber"])
        #     except Exception:
        #         pass

        return Customer(**props)

        # data = record.data() if hasattr(record, "data") else dict(record)

        # if len(data) == 1:
        #     val = next(iter(data.values()))
        #     if hasattr(val, "items") or hasattr(val, "_properties"):
        #         try:
        #             props = dict(val)
        #         except Exception:
        #             props = getattr(val, "_properties", {}) or {}
        #     else:
        #         props = data
        # else:
        #     props = data

        # if "creditLimit" in props and props["creditLimit"] is not None:
        #     try:
        #         props["creditLimit"] = float(props["creditLimit"])
        #     except Exception:
        #         pass

        # if "customerNumber" in props and props["customerNumber"] is not None:
        #     try:
        #         props["customerNumber"] = int(props["customerNumber"])
        #     except Exception:
        #         pass

        # return Customer(**props)

    def get_all(self) -> List[Customer]:
        q = "MATCH (c:Customer) RETURN c"
        with self.driver.session(database=self.database) as session:
            results = session.run(q)
            customers = [self._record_to_customer(r) for r in results]
            return customers

    def get_by_id(self, customer_id: str) -> Optional[Customer]:
        q = "MATCH (c:Customer {customerID: $customerID}) RETURN c LIMIT 1"
        with self.driver.session(database=self.database) as session:
            rec = session.run(q, customerID=customer_id).single()
            return self._record_to_customer(rec) if rec else None

    def create(self, customer: Customer) -> Customer:
        props = customer.model_dump(exclude_none=True) if hasattr(customer, "model_dump") else customer.dict(exclude_none=True)
        q = "CREATE (c:Customer $props) RETURN c"
        with self.driver.session(database=self.database) as session:
            rec = session.run(q, props=props).single()
            return self._record_to_customer(rec)

    def update(self, customer_id: str, customer: Customer) -> Optional[Customer]:
        props = customer.model_dump(exclude_none=True) if hasattr(customer, "model_dump") else customer.dict(exclude_none=True)
        props.pop("customerID", None)
        q = "MATCH (c:Customer {customerID: $customerID}) SET c += $props RETURN c LIMIT 1"
        with self.driver.session(database=self.database) as session:
            rec = session.run(q, customerID=customer_id, props=props).single()
            return self._record_to_customer(rec) if rec else None

    def delete(self, customer_id: str) -> bool:
        q = "MATCH (c:Customer {customerID: $customerID}) WITH c LIMIT 1 DETACH DELETE c RETURN true AS deleted"
        with self.driver.session(database=self.database) as session:
            rec = session.run(q, customerID=customer_id).single()
            return bool(rec and rec.get("deleted", False))

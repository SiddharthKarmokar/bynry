# Assumption: Data is relational. Products belong to a company.
products = [
    {"id": 123, "company_id": 1, "name": "Widget A", "sku": "WID-001", "type": "electronics", "supplier_id": 789},
    {"id": 124, "company_id": 1, "name": "Widget B", "sku": "WID-002", "type": "furniture", "supplier_id": 790},
    {"id": 125, "company_id": 2, "name": "Gadget X", "sku": "GAD-888", "type": "electronics", "supplier_id": 789}
]

warehouses = [
    {"id": 456, "company_id": 1, "name": "Main Warehouse"},
    {"id": 457, "company_id": 1, "name": "East Coast Hub"}
]

# Stock levels: Link Product <-> Warehouse
stock = [
    {"product_id": 123, "warehouse_id": 456, "quantity": 5},   # Low stock!
    {"product_id": 123, "warehouse_id": 457, "quantity": 100}, # Healthy stock
    {"product_id": 124, "warehouse_id": 456, "quantity": 2},   # Low stock
]

suppliers = [
    {"id": 789, "name": "Supplier Corp", "email": "orders@supplier.com"},
    {"id": 790, "name": "FurniCo", "email": "sales@furnico.com"}
]

sales_history = [
    # Product 123 sells about 0.4 units/day (12 units in 30 days)
    {"product_id": 123, "quantity": 12, "days_ago": 15},
    # Product 124 has NO recent sales (inactive)
]
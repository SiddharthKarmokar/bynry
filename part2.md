## DataBase Design
### Core Entities
```SQL
CREATE TABLE Companies (
    id INT PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE Warehouses (
    id INT PRIMARY KEY,
    company_id INT FOREIGN KEY REFERENCES Companies(id),
    name VARCHAR(255),
    location_address TEXT
);

CREATE TABLE Products (
    id INT PRIMARY KEY,
    sku VARCHAR(50) UNIQUE NOT NULL,     
    name VARCHAR(255),
    is_bundle BOOLEAN DEFAULT FALSE, base_price DECIMAL(10, 2)
);

CREATE TABLE Inventory (
    id INT PRIMARY KEY,
    warehouse_id INT FOREIGN KEY REFERENCES Warehouses(id),
    product_id INT FOREIGN KEY REFERENCES Products(id),
    quantity_on_hand INT DEFAULT 0,
    -- Constraint: Prevent duplicate rows for the same product in the same warehouse
    UNIQUE(warehouse_id, product_id)
);

CREATE TABLE InventoryLog (
    id INT PRIMARY KEY,
    inventory_id INT FOREIGN KEY REFERENCES Inventory(id),
    change_amount INT, -- Can be positive (stock in) or negative (stock out)
    reason VARCHAR(100), -- e.g., "Sale", "Restock", "Damaged"
    changed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE Suppliers (
    id INT PRIMARY KEY,
    name VARCHAR(255),
    contact_email VARCHAR(255)
);

CREATE TABLE ProductSuppliers (
    id INT PRIMARY KEY,
    supplier_id INT FOREIGN KEY REFERENCES Suppliers(id),
    product_id INT FOREIGN KEY REFERENCES Products(id),
    cost_price DECIMAL(10, 2) -- Different suppliers might charge different prices
);

CREATE TABLE BundleItems (
    id INT PRIMARY KEY,
    parent_bundle_id INT FOREIGN KEY REFERENCES Products(id),
    child_product_id INT FOREIGN KEY REFERENCES Products(id),
    quantity_required INT
);
```
### Explanation
---

> The InventoryLog Table:

Requirement: "Track when inventory levels change."

Decision: You should never rely solely on the current quantity column to track history. By adding a Log table, every time stock moves, we write a new row. This lets you replay history to see exactly what stock levels were on a specific date.

> The BundleItems Table:

Requirement: "Bundles containing other products."

Decision: This is a "Recursive Relationship" (Many-to-Many). A specific table is needed to map the "Parent" (The Bundle) to the "Children" (The components). This allows a single component (e.g., a USB cable) to be part of many different bundles.

> The Unique(warehouse_id, product_id) Constraint:

Decision: In the Inventory table, this ensures database integrity. It makes it physically impossible to have two separate rows for "iPhone 15" in "Warehouse A," which would confuse the counting logic.

### Identified Gaps (Questions for Product Team)
---
These are the missing pieces of information that could break the design if we don't clarify them now:

### Bundle Logic:

Question: Are bundles "pre-assembled" and stored on the shelf (meaning they have their own inventory count), or are they "virtual" bundles that are assembled only when an order is placed (meaning we subtract stock from the individual components)?

Impact: If they are virtual, the Bundle itself should never have a row in the Inventory table.

### Supplier Relationship:

Question: "Suppliers provide products to companies." Does a supplier have a contract with the Company directly, or do they just supply the Product regardless of the company?

Impact: Currently, I linked Suppliers to Products. If Suppliers are exclusive to specific Companies, we need a link between Suppliers and Companies.

### User Accountability:

Question: Who is changing the inventory?

Impact: The requirements didn't mention users. We usually need a User table and a user_id column in the InventoryLog to know who made the mistake if stock goes missing.

### Currency:

Question: Do different warehouses or suppliers operate in different currencies?

Impact: If so, we need a currency_code column in the Price/Cost fields.
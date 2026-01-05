import mock_db

THRESHOLDS = {
    "electronics": 20,
    "furniture": 5,
    "default": 10
}

def get_recent_sales_velocity(product_id, days_window=30):
    """
    Calculates avg items sold per day.
    Returns: (daily_rate, has_activity_boolean)
    """
    total_sold = sum(s['quantity'] for s in mock_db.sales_history 
                     if s['product_id'] == product_id and s['days_ago'] <= days_window)
    
    daily_rate = total_sold / days_window if days_window > 0 else 0
    return daily_rate, total_sold > 0

def process_company_alerts(company_id):
    """
    Main logic coordinator. Fetches data, applies rules, constructs response objects.
    """
    alerts = []
    company_products = [p for p in mock_db.products if p["company_id"] == company_id]

    for product in company_products:
        threshold = THRESHOLDS.get(product["type"], THRESHOLDS["default"])
        
        # Business Rule: Only alert for products with recent sales activity
        daily_rate, has_activity = get_recent_sales_velocity(product["id"])
        if not has_activity:
            continue 

        product_stocks = [s for s in mock_db.stock if s["product_id"] == product["id"]]
        
        for stock_record in product_stocks:
            if stock_record["quantity"] < threshold:
                
                wh = next((w for w in mock_db.warehouses if w["id"] == stock_record["warehouse_id"]), None)
                sup = next((s for s in mock_db.suppliers if s["id"] == product["supplier_id"]), None)
                
                # Edge Case: Avoid division by zero
                days_out = int(stock_record["quantity"] / daily_rate) if daily_rate > 0 else 999
                
                alerts.append({
                    "product_id": product["id"],
                    "product_name": product["name"],
                    "sku": product["sku"],
                    "warehouse_id": wh["id"] if wh else None,
                    "warehouse_name": wh["name"] if wh else "Unknown",
                    "current_stock": stock_record["quantity"],
                    "threshold": threshold,
                    "days_until_stockout": days_out,
                    "supplier": {
                        "id": sup["id"] if sup else None,
                        "name": sup["name"] if sup else "Unknown",
                        "contact_email": sup["email"] if sup else None
                    }
                })
    
    return alerts
from flask import Blueprint, jsonify
from business_logic import process_company_alerts

api_bp = Blueprint('api', __name__)

@api_bp.route('/companies/<int:company_id>/alerts/low-stock', methods=['GET'])
def get_low_stock(company_id):
    try:
        alerts = process_company_alerts(company_id)
        
        return jsonify({
            "alerts": alerts,
            "total_alerts": len(alerts)
        }), 200
        
    except Exception as e:
        # Edge Case: Global error handler for this route
        return jsonify({"error": "Internal Server Error", "details": str(e)}), 500
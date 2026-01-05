# main.py
from flask import Flask
from routes import api_bp

app = Flask(__name__)

app.register_blueprint(api_bp, url_prefix='/api')

@app.route('/')
def home():
    return "The Inventory API is running! Go to /api/companies/1/alerts/low-stock"

if __name__ == '__main__':
    print("Server running on http://127.0.0.1:5000")
    app.run(debug=True)
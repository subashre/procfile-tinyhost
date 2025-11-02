import datetime
import random # <--- NEW IMPORT
from flask import Flask, request, jsonify, render_template # <--- ADDED render_template
from flask_cors import CORS

# --- App Initialization ---
app = Flask(__name__)
# Enable CORS to allow your HTML file to talk to this server
CORS(app) 

# =================================================================
# --- NO MORE SQL! HERE IS OUR MOCK DATABASE ---
# =================================================================

# We define all our products here
MOCK_PRODUCTS = [
    {
        "product_id": 1,
        "name": "iPhone 15 Pro",
        "brand": "Apple",
        "category": "Electronics",
        "description": "The latest iPhone with the A17 Pro chip and Titanium design."
    },
    {
        "product_id": 2,
        "name": "Sony WH-1000XM5 Headphones",
        "brand": "Sony",
        "category": "Electronics",
        "description": "Industry-leading noise-canceling wireless headphones with premium sound."
    },
    {
        "product_id": 3,
        "name": "Samsung QN90C QLED TV",
        "brand": "Samsung",
        "category": "Electronics",
        "description": "A stunning 4K QLED TV with Mini LED technology for incredible contrast."
    }
]

# We define all the different store listings for those products
MOCK_LISTINGS = [
    {
        "listing_id": 1,
        "product_id": 1, # Belongs to iPhone
        "vendor": "Amazon",
        "price": 999.00,
        "url": "https://www.amazon.com"
    },
    {
        "listing_id": 2,
        "product_id": 1, # Belongs to iPhone
        "vendor": "Flipkart",
        "price": 1020.50,
        "url": "https://www.flipkart.com"
    },
    {
        "listing_id": 3,
        "product_id": 2, # Belongs to Sony Headphones
        "vendor": "Best Buy",
        "price": 398.00,
        "url": "https://www.bestbuy.com"
    },
    {
        "listing_id": 4,
        "product_id": 2, # Belongs to Sony Headphones
        "vendor": "Amazon",
        "price": 399.99,
        "url": "https://www.amazon.com"
    },
    {
        "listing_id": 5,
        "product_id": 3, # Belongs to Samsung TV
        "vendor": "Samsung Store",
        "price": 1499.00,
        "url": "https://www.samsung.com"
    }
]

# =================================================================
# --- API Routes ---
# =================================================================

# NEW: Route to serve the index.html from the 'templates' folder
@app.route('/')
def serve_index():
    # If TinyHost is configured to serve index.html automatically, you can remove this.
    # However, this is the standard Flask way to serve the homepage.
    return render_template('index.html') 


@app.route('/search', methods=['GET'])
def search_products():
    """
    Searches the MOCK_PRODUCTS and MOCK_LISTINGS.
    """
    query = request.args.get('q', '').lower()

    # To show all products if search is empty (optional, but nice)
    if not query:
        products_to_return = MOCK_PRODUCTS
    else:
        products_to_return = [
            p for p in MOCK_PRODUCTS 
            if query in p['name'].lower() or query in p['brand'].lower() or query in p['category'].lower()
        ]

    final_results = []
    for product in products_to_return:
        product_copy = product.copy()
        product_copy['listings'] = [
            listing for listing in MOCK_LISTINGS 
            if listing['product_id'] == product['product_id']
        ]
        final_results.append(product_copy)
            
    return jsonify(final_results)

# NEW: The missing API endpoint for price prediction
@app.route('/predict-price/<int:listing_id>', methods=['GET'])
def predict_price(listing_id):
    """
    Simulates an AI price prediction for a given product listing ID.
    """
    
    current_listing = next((listing for listing in MOCK_LISTINGS if listing['listing_id'] == listing_id), None)
    
    if not current_listing:
        return jsonify({"error": "Listing not found"}), 404

    current_price = current_listing['price']

    # Simulate the AI Prediction Logic (simple random fluctuation)
    # Generate a random change factor between 0.95 (5% drop) and 1.03 (3% rise)
    change_factor = random.uniform(0.95, 1.03)
    
    predicted_price = current_price * change_factor

    return jsonify({
        "listing_id": listing_id,
        "current_price": current_price,
        "prediction_for_30_days_from_now": predicted_price,
        "prediction_date": (datetime.date.today() + datetime.timedelta(days=30)).isoformat(),
        "confidence": "High"
    })


# --- Run the App ---
if __name__ == '__main__':
    print("Server is starting... (No database needed!)")
    app.run(host='127.0.0.1', port=5004, debug=True)

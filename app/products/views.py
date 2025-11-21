from flask import render_template
from app.products import products_bp


@products_bp.route("/")
def list_products():
    items = [
        {"name": "Flask Lab App", "price": "Free", "category": "Education"},
        {"name": "Crypto Funding Monitor", "price": "Private", "category": "Trading"},
        {"name": "Solana Analytics Pipeline", "price": "Private", "category": "Analytics"},
    ]
    return render_template("products/list.html", items=items)

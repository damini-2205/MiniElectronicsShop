import os
from flask import Flask, render_template, session, redirect, url_for, jsonify

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY")
products = [
    {
        "id": 1,
        "name": "Dell Inspiron Laptop",
        "price": 55000,
        "category": "Computers",
        "description": "Powerful laptop for work and study.",
        "image": "https://images.unsplash.com/photo-1496181133206-80ce9b88a853?auto=format&fit=crop&w=800&q=80"
    },
    {
        "id": 2,
        "name": "Samsung Smartphone",
        "price": 25000,
        "category": "Mobiles",
        "description": "Modern smartphone with a stylish design.",
        "image": "https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?auto=format&fit=crop&w=800&q=80"
    },
    {
        "id": 3,
        "name": "Wireless Headphones",
        "price": 2500,
        "category": "Audio",
        "description": "Enjoy clear sound and wireless freedom.",
        "image": "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?auto=format&fit=crop&w=800&q=80"
    },
    {
        "id": 4,
        "name": "Smartwatch",
        "price": 4000,
        "category": "Wearables",
        "description": "Track your fitness and daily activities.",
        "image": "https://images.unsplash.com/photo-1523275335684-37898b6baf30?auto=format&fit=crop&w=800&q=80"
    },
    {
        "id": 5,
        "name": "Mechanical Keyboard",
        "price": 3000,
        "category": "Accessories",
        "description": "Comfortable keyboard for work and gaming.",
        "image": "https://images.unsplash.com/photo-1587829741301-dc798b83add3?auto=format&fit=crop&w=800&q=80"
    },
    {
        "id": 6,
        "name": "Digital Camera",
        "price": 35000,
        "category": "Accessories",
        "description": "Capture your favourite moments in detail.",
        "image": "https://images.unsplash.com/photo-1516035069371-29a1b244cc32?auto=format&fit=crop&w=800&q=80"
    }
]


@app.route("/")
def home():
    cart = session.get("cart", {})

    cart_count = sum(cart.values())

    cart_items = []
    total = 0

    for product_id, quantity in cart.items():
        product = next(
            (p for p in products if p["id"] == int(product_id)),
            None
        )

        if product:
            item_total = product["price"] * quantity
            total += item_total

            cart_items.append({
                "product": product,
                "quantity": quantity,
                "item_total": item_total
            })

    return render_template(
        "index.html",
        products=products,
        cart_items=cart_items,
        cart_count=cart_count,
        total=total
    )

@app.route("/add-to-cart/<int:product_id>")
def add_to_cart(product_id):
    cart = session.get("cart", {})
    product_id = str(product_id)

    if product_id in cart:
        cart[product_id] += 1
    else:
        cart[product_id] = 1

    session["cart"] = cart

    return redirect(url_for("home") + "#cart")





@app.route("/update-cart/<int:product_id>/<action>")
def update_cart(product_id, action):

    cart = session.get("cart", {})
    product_id = str(product_id)

    if product_id in cart:

        if action == "increase":
            cart[product_id] += 1

        elif action == "decrease":
            cart[product_id] -= 1

            if cart[product_id] <= 0:
                del cart[product_id]

    session["cart"] = cart

    return jsonify({"success": True, "cart": cart})


@app.route("/remove-from-cart/<int:product_id>")
def remove_from_cart(product_id):

    cart = session.get("cart", {})
    product_id = str(product_id)

    if product_id in cart:
        del cart[product_id]

    session["cart"] = cart

    return jsonify({"success": True})
@app.route("/cart")
def view_cart():
    cart = session.get("cart", {})
    cart_items = []
    total = 0

    for product_id, quantity in cart.items():
        product = next(
            (p for p in products if p["id"] == int(product_id)),
            None
        )

        if product:
            item_total = product["price"] * quantity
            total += item_total

            cart_items.append({
                "product": product,
                "quantity": quantity,
                "item_total": item_total
            })

    return render_template(
        "cart.html",
        cart_items=cart_items,
        total=total
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)

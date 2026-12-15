import os
import json

import pymysql
import boto3
from dotenv import load_dotenv
from flask import (
    Flask,
    jsonify,
    redirect,
    render_template,
    request,
    session,
    url_for,
)

load_dotenv()

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY")

lambda_client = boto3.client(
    "lambda",
    region_name=os.getenv("AWS_REGION", "us-east-1")
)

LAMBDA_FUNCTION_NAME = os.getenv("LAMBDA_FUNCTION_NAME")


def get_db_connection():
    """Create a connection to the Amazon RDS MySQL database."""
    return pymysql.connect(
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT", "3306")),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME"),
        cursorclass=pymysql.cursors.DictCursor,
    )


def get_products():
    """Return all products stored in RDS."""
    connection = get_db_connection()
    try:
        with connection.cursor() as cursor:
            cursor.execute(
                """
                SELECT id, name, price, category, description, image
                FROM products
                ORDER BY id
                """
            )
            return cursor.fetchall()
    finally:
        connection.close()


def build_cart(cart):
    """Build cart details using the current product information in RDS."""
    if not cart:
        return [], 0

    products = get_products()
    product_map = {int(product["id"]): product for product in products}

    cart_items = []
    total = 0

    for product_id, quantity in cart.items():
        try:
            product_id = int(product_id)
            quantity = int(quantity)
        except (TypeError, ValueError):
            continue

        product = product_map.get(product_id)
        if not product or quantity <= 0:
            continue

        item_total = product["price"] * quantity
        total += item_total

        cart_items.append(
            {
                "product": product,
                "quantity": quantity,
                "item_total": item_total,
            }
        )

    return cart_items, total


@app.route("/")
def home():
    products = get_products()
    cart = session.get("cart", {})
    cart_items, total = build_cart(cart)
    cart_count = sum(int(quantity) for quantity in cart.values())

    order_id = session.pop("last_order_id", None)

    return render_template(
        "index.html",
        products=products,
        cart_items=cart_items,
        cart_count=cart_count,
        total=total,
        order_id=order_id,
    )


@app.route("/add-to-cart/<int:product_id>")
def add_to_cart(product_id):
    products = get_products()
    if not any(int(product["id"]) == product_id for product in products):
        return redirect(url_for("home"))

    cart = session.get("cart", {})
    product_key = str(product_id)
    cart[product_key] = int(cart.get(product_key, 0)) + 1
    session["cart"] = cart

    return redirect(url_for("home") + "#cart")


@app.route("/update-cart/<int:product_id>/<action>")
def update_cart(product_id, action):
    if action not in ("increase", "decrease"):
        return jsonify({"success": False, "message": "Invalid cart action."}), 400

    cart = session.get("cart", {})
    product_key = str(product_id)

    if product_key not in cart:
        return jsonify({"success": False, "message": "Product is not in the cart."}), 404

    quantity = int(cart[product_key])

    if action == "increase":
        quantity += 1
    else:
        quantity -= 1

    if quantity <= 0:
        cart.pop(product_key, None)
    else:
        cart[product_key] = quantity

    session["cart"] = cart
    return jsonify({"success": True, "cart": cart})


@app.route("/remove-from-cart/<int:product_id>")
def remove_from_cart(product_id):
    cart = session.get("cart", {})
    cart.pop(str(product_id), None)
    session["cart"] = cart
    return jsonify({"success": True})


@app.route("/cart")
def view_cart():
    # Keep older /cart links working, but show the complete shop page.
    return redirect(url_for("home") + "#cart")


@app.route("/checkout", methods=["POST"])
def checkout():
    cart = session.get("cart", {})

    selected_ids = set(request.form.getlist("selected_products"))
    selected_cart = {
        product_id: int(quantity)
        for product_id, quantity in cart.items()
        if product_id in selected_ids
    }

    if not selected_cart:
        return "Please select at least one product to purchase.", 400

    customer_name = request.form.get("customer_name", "").strip()
    customer_email = request.form.get("customer_email", "").strip()

    if not customer_name or not customer_email:
        return "Please enter your name and email.", 400

    cart_items, total = build_cart(selected_cart)
    if not cart_items:
        return "The selected products are no longer available in your cart.", 400

    connection = get_db_connection()
    try:
        with connection.cursor() as cursor:
            cursor.execute(
                """
                INSERT INTO orders
                    (customer_name, customer_email, total_amount, status)
                VALUES (%s, %s, %s, %s)
                """,
                (customer_name, customer_email, total, "Pending"),
            )
            order_id = cursor.lastrowid

            for item in cart_items:
                product = item["product"]
                cursor.execute(
                    """
                    INSERT INTO order_items
                        (order_id, product_id, quantity, price_at_purchase)
                    VALUES (%s, %s, %s, %s)
                    """,
                    (
                        order_id,
                        product["id"],
                        item["quantity"],
                        product["price"],
                    ),
                )

        connection.commit()

        # Send order notification through AWS Lambda.
        try:
            payload = {
                "order_id": int(order_id),
                "customer_name": customer_name,
                "customer_email": customer_email,
                "order_total": float(total),
            }

            lambda_client.invoke(
                FunctionName=LAMBDA_FUNCTION_NAME,
                InvocationType="Event",
                Payload=json.dumps(payload).encode("utf-8"),
            )

        except Exception:
            app.logger.exception("Order notification Lambda invocation failed")

        # Remove only the products included in this order.
        for product_id in selected_cart:
            cart.pop(product_id, None)

        session["cart"] = cart
        session["last_order_id"] = order_id

        return redirect(url_for("home") + "#cart")

    except Exception:
        connection.rollback()
        app.logger.exception("Order creation failed")
        return "Unable to place the order. Please try again.", 500

    finally:
        connection.close()


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)

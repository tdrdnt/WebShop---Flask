from flask import Flask, render_template, request, redirect, url_for, session, jsonify, flash
import json
import os
from products import product_list

app = Flask(__name__)
app.secret_key = 'secret-key'

ORDERS_FILE = 'submitted_data/orders.json'

users = {
    "ana": "parola123",
    "mihai": "secret2025"
}

@app.route('/')
def index():
    return render_template('products.html', products=product_list)

@app.route("/cart")
def cart():
    cart = session.get("cart", {})
    items = []
    for product_id, qty in cart.items():
        product = next((p for p in product_list if p['id'] == int(product_id)), None)
        if product:
            items.append((product, qty))
    return render_template("cart.html", items=items)

@app.route('/cart/add-item', methods=['POST'])
def add_to_cart():
    product_id = request.args.get('id')
    if product_id:
        cart = session.get('cart', {})
        cart[product_id] = cart.get(product_id, 0) + 1
        session['cart'] = cart
        session['cart_size'] = sum(cart.values())
    return redirect(url_for('cart'))

@app.route('/cart/remove-item')
def remove_from_cart():
    product_id = request.args.get('id')
    cart = session.get('cart', {})
    if product_id in cart:
        cart.pop(product_id)
        session['cart'] = cart
        session['cart_size'] = sum(cart.values())
    return redirect(url_for('cart'))

@app.route('/checkout', methods=['GET', 'POST'])
def checkout():
    if 'username' not in session:
        # Nu e logat, redirecționează la login
        return redirect(url_for('login'))
    
    if request.method == 'POST':
        full_name = request.form.get('full_name')
        email = request.form.get('email')
        phone = request.form.get('phone')
        address = request.form.get('address')
        payment_method = request.form.get('payment_method')

        if not all([full_name, email, phone, address, payment_method]):
            return "Toate câmpurile sunt obligatorii!", 400

        # Procesare comandă (poți salva date, trimite mail, etc)

        # Golește coșul după finalizarea comenzii
        session.pop('cart', None)
        session['cart_size'] = 0

        # Redirecționează spre pagina principală sau alta
        return redirect(url_for('index'))

    return render_template('checkout.html')


@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        if username:
            session['username'] = username
            flash("Autentificare reușită!")
            return redirect(url_for('index'))
        else:
            flash("Introdu un nume de utilizator.")
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.pop('username', None)
    flash("Te-ai delogat.")
    return redirect(url_for('index'))

@app.context_processor
def inject_cart_size():
    return {
        'cart_size': session.get('cart_size', 0),
        'username': session.get('username')
    }

if __name__ == '__main__':
    app.run(debug=True)

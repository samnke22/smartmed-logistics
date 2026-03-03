from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from app import db
from app.models.order import Order, OrderItem
from app.models.inventory import InventoryItem
from datetime import datetime
import random
import string

order_bp = Blueprint('orders', __name__)

def generate_order_number():
    return f"ORD-{datetime.now().strftime('%Y%m%d')}-{random.randint(1000, 9999)}"

@order_bp.route('/')
@login_required
def list_orders():
    orders = Order.query.all()
    return render_template('orders/list.html', orders=orders)

@order_bp.route('/<int:order_id>')
@login_required
def view_order(order_id):
    order = Order.query.get_or_404(order_id)
    return render_template('orders/view.html', order=order)

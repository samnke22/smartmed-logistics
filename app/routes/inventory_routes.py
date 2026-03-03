from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required
from app import db
from app.models.inventory import InventoryItem
from datetime import datetime

inventory_bp = Blueprint('inventory', __name__)

@inventory_bp.route('/')
@login_required
def list_inventory():
    items = InventoryItem.query.all()
    return render_template('inventory/list.html', items=items)

@inventory_bp.route('/add', methods=['GET', 'POST'])
@login_required
def add_item():
    if request.method == 'POST':
        item = InventoryItem(
            sku=request.form.get('sku'),
            name=request.form.get('name'),
            category=request.form.get('category'),
            quantity=int(request.form.get('quantity', 0)),
            unit=request.form.get('unit'),
            location=request.form.get('location')
        )
        
        db.session.add(item)
        db.session.commit()
        
        flash('Item added successfully!', 'success')
        return redirect(url_for('inventory.list_inventory'))
    
    return render_template('inventory/add.html')

@inventory_bp.route('/edit/<int:item_id>', methods=['GET', 'POST'])
@login_required
def edit_item(item_id):
    item = InventoryItem.query.get_or_404(item_id)
    
    if request.method == 'POST':
        item.name = request.form.get('name', item.name)
        item.category = request.form.get('category', item.category)
        item.quantity = int(request.form.get('quantity', item.quantity))
        item.unit = request.form.get('unit', item.unit)
        item.location = request.form.get('location', item.location)
        
        db.session.commit()
        flash('Item updated successfully!', 'success')
        return redirect(url_for('inventory.list_inventory'))
    
    return render_template('inventory/edit.html', item=item)

from flask import Blueprint, render_template, request, redirect, url_for
from models import Order, User

# Blueprintの作成（元のまま）
order_bp = Blueprint('order', __name__, url_prefix='/orders')


@order_bp.route('/')
def list():
    orders = Order.select()
    return render_template('order_list.html', title='記録一覧', items=orders)


@order_bp.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        thrower_id = request.form['thrower_id']
        target_id = request.form['target_id']
        Order.create(thrower=thrower_id, target=target_id)
        return redirect(url_for('order.list'))
    
    users = User.select()
    return render_template('order_add.html', users=users)


@order_bp.route('/edit/<int:order_id>', methods=['GET', 'POST'])
def edit(order_id):
    order = Order.get_or_none(Order.id == order_id)
    if not order:
        return redirect(url_for('order.list'))

    if request.method == 'POST':
        order.thrower = request.form['thrower_id']
        order.target = request.form['target_id']
        order.save()
        return redirect(url_for('order.list'))

    users = User.select()
    return render_template('order_edit.html', order=order, users=users)
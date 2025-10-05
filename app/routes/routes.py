from flask import Blueprint, request, render_template, redirect, url_for, flash
from app.forms import *
from app.models.products import *



main = Blueprint("main", __name__)


@main.route("/")
def index():
    products = Product.query.all()
    return render_template("index.html", products = products)



@main.route('/add', methods=['GET', 'POST'])
def add_product():
    form = ProductForm()
    if form.validate_on_submit():
        new_product = Product(
            name=form.name.data,
            quantity=form.quantity.data,
            price=form.price.data
        )
        db.session.add(new_product)
        db.session.commit()
        flash("Product added successfully!", "success")
        return redirect(url_for('main.index'))
    return render_template('add_product.html', form=form)



@main.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_product(id):
    product = Product.query.get_or_404(id)
    form = ProductForm(obj=product)
    if form.validate_on_submit():
        product.name = form.name.data
        product.quantity = form.quantity.data
        product.price = form.price.data
        db.session.commit()
        flash("Product updated successfully!", "info")
        return redirect(url_for('main.index'))
    return render_template('edit_product.html', form=form)



@main.route('/delete/<int:id>')
def delete_product(id):
    product = Product.query.get_or_404(id)
    db.session.delete(product)
    db.session.commit()
    flash("Product deleted!", "danger")
    return redirect(url_for('main.index'))



@main.route('/stock/<int:id>', methods=['GET', 'POST'])
def stock(id):
    product = Product.query.get_or_404(id)
    form = StockForm()
    if form.validate_on_submit():
        if form.action.data == 'in':
            product.quantity += form.amount.data
        elif form.action.data == 'out':
            if product.quantity >= form.amount.data:
                product.quantity -= form.amount.data
            else:
                flash("Not enough stock!", "danger")
                return redirect(url_for('main.stock', id=id))
        db.session.commit()
        flash("Stock updated!", "success")
        return redirect(url_for('main.index'))
    return render_template('stock.html', form=form, product=product)



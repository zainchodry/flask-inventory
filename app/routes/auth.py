from flask import Blueprint, render_template, redirect, url_for, flash, request
from app.extenshions import *
from app.models.users import *
from app.forms import RegisterForm, LoginForm
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import login_user, logout_user




auth = Blueprint("auth", __name__)


@auth.route("/register", methods = ["GET", "POST"])
def register():
    form = RegisterForm()
    if request.method == 'POST':
        if form.validate_on_submit():

            if User.query.filter_by(email = form.email.data).first():
                flash("Email IS ALready Exists", "danger")
                return redirect(url_for("auth.register"))
            
            if form.password.data != form.confirm_password.data:
                flash("Password IS Not Same", "danger")
                return redirect(url_for("auth.register"))
            
            if len(form.password.data) < 8:
                flash("Password Is Greater Than 8 Difits", "danger")
                return redirect(url_for("auth.register"))
            
            hash_password = generate_password_hash(form.password.data)
            user = User(
                username = form.username.data,
                email = form.email.data,
                password = hash_password
            )
            db.session.add(user)
            db.session.commit()
            flash("Account Were Created Successfully", "info")
            return redirect(url_for("auth.login"))
    return render_template("register.html", form = form)





@auth.route("/login", methods = ["GET", "POST"])
def login():
    form = LoginForm()
    if request.method == 'POST':
        if form.validate_on_submit():
            user = User.query.filter_by(email = form.email.data).first()
            if user and check_password_hash(user.password, form.password.data):
                login_user(user)
                flash("You Login Successfully", "info")
                return redirect(url_for("main.index"))
            else:
                flash("Email And Password Will Not Correct", "danger")
                return redirect(url_for("auth.login"))
    return render_template("login.html", form = form)




@auth.route("/logout", methods = ["GET", "POST"])
def logout():
    logout_user()
    flash("You Logout Successfully", "info")
    return redirect(url_for("auth.login"))





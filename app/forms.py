from flask_wtf import FlaskForm
from wtforms import StringField, IntegerField, PasswordField, EmailField, SubmitField, FloatField, SelectField
from wtforms.validators import EqualTo, Length, DataRequired, NumberRange




class RegisterForm(FlaskForm):
    username = StringField("Full-Name", validators=[DataRequired()])
    email = EmailField("Email", validators=[DataRequired()])
    password = PasswordField("Password", validators=[DataRequired()])
    confirm_password = PasswordField("Confirm-Password", validators=[DataRequired(), EqualTo('password', message="Password Will Not Same")])

    submit = SubmitField("Register")





class LoginForm(FlaskForm):
    email = EmailField("Email", validators=[DataRequired()])
    password = PasswordField("Password", validators=[DataRequired()])

    submit = SubmitField("Login")




class ProductForm(FlaskForm):
    name = StringField("Product Name", validators=[DataRequired()])
    quantity = IntegerField("Quantity", validators=[DataRequired(), NumberRange(min=0)])
    price = FloatField("Price", validators=[DataRequired(), NumberRange(min=0)])
    submit = SubmitField("Save")

class StockForm(FlaskForm):
    action = SelectField("Action", choices=[('in', 'Stock In'), ('out', 'Stock Out')])
    amount = IntegerField("Amount", validators=[DataRequired(), NumberRange(min=1)])
    submit = SubmitField("Update")

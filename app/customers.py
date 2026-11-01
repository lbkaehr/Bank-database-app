from flask import Blueprint, render_template, request, flash, redirect, url_for

customers = Blueprint('customers', __name__)

@customers.route('/')
def home():
    return render_template("customers/customers.html")


@customers.route('/create')
def create():
    return render_template('customers/form.html')


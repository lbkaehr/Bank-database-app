from flask import Blueprint, render_template, request, flash, redirect, url_for
from . import db
from .models import AccountType, Customer
from sqlalchemy import select
accounts = Blueprint('accounts', __name__)

@accounts.route('/')
def home():
    return render_template("/accounts/accounts.html")

@accounts.route('/create',methods=['GET','POST'])
def create():
    types = db.session.scalars(select(AccountType).order_by(AccountType.type_name)).all()
    customers = db.session.scalars(select(Customer).order_by(Customer.customer_id)).all()
    return render_template("/accounts/form.html", types=types, customers=customers)

@accounts.route('/list')
def list():
    return render_template("/accounts/list.html")
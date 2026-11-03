from flask import Blueprint, render_template, request, flash, redirect, url_for
from . import db
from .models import AccountType, Customer, Account
from sqlalchemy import select
accounts = Blueprint('accounts', __name__)

@accounts.route('/')
def home():
    return render_template("/accounts/accounts.html")

@accounts.route('/create',methods=['GET','POST'])
def create():
    types = db.session.scalars(select(AccountType).order_by(AccountType.type_name)).all()
    customers = db.session.scalars(select(Customer).order_by(Customer.customer_id)).all()
    if request.method == 'POST':
        owner_id = request.form.get('owner_id',type=int)
        account_name = request.form.get('account_name')
        type_id = request.form.get('type_id',type=int)
        balance_cents = request.form.get('balance_cents',type=int)
        if balance_cents is None:
            balance_cents = 0
        elif balance_cents < 0:
            flash('Cannot have a negative starting balance', category='error')
        new_Account = Account(owner_id = owner_id, account_name = account_name, type_id = type_id, balance_cents = balance_cents)
        db.session.add(new_Account)
        db.session.commit()
        flash('Account Created!', category='success')
    return render_template("/accounts/form.html", types=types, customers=customers)

@accounts.route('/list')
def list():
    rows = db.session.scalars(select(Account).order_by(Account.account_number)).all()
    return render_template("/accounts/list.html", accounts=rows)
from flask import Blueprint, render_template, request, flash, redirect, url_for, abort
from . import db
from .models import AccountType, Customer, Account, Transaction
from sqlalchemy import select, or_
accounts = Blueprint('accounts', __name__)


# Renders Accounts Home
@accounts.route('/')
def home():
    return render_template("/accounts/accounts.html")


@accounts.route('/create',methods=['GET','POST'])
def create():
    # Scalars for dropdown selection coming from AccountType and Customer tables
    types = db.session.scalars(select(AccountType).order_by(AccountType.type_name)).all()
    customers = db.session.scalars(select(Customer).order_by(Customer.customer_id)).all()

    # POST request handling
    if request.method == 'POST':
        owner_id = request.form.get('owner_id',type=int)
        account_name = request.form.get('account_name')
        type_id = request.form.get('type_id',type=int)
        balance_cents = request.form.get('balance_cents',type=int)

        # Restrict balance to 0 or higher
        if balance_cents is None:
            balance_cents = 0
        elif balance_cents < 0:
            flash('Cannot have a negative starting balance', category='error')

        # insert account into database
        new_Account = Account(owner_id = owner_id, account_name = account_name, type_id = type_id, balance_cents = balance_cents)
        db.session.add(new_Account)
        db.session.commit()
        flash('Account Created!', category='success')
    return render_template("/accounts/form.html", types=types, customers=customers)

@accounts.route('/list')
def list():
    # Get rows of table from Account, pass into accounts/list.html to display
    rows = db.session.scalars(select(Account).order_by(Account.account_number)).all()
    return render_template("/accounts/list.html", accounts=rows)

@accounts.route('/<int:account_number>/edit', methods=['GET', 'POST'])
def edit(account_number):

    # Prevent editing a non-existant account
    account = db.session.get(Account, account_number)
    if account is None:
        abort(404)

    if request.method == "POST":
        owner_id = request.form.get("owner_id", type=int)
        type_id = request.form.get("type_id",type=int)

        # Gets values and commits the changes to database
        if db.session.get(Customer, owner_id) is None or db.session.get(AccountType, type_id) is None:
            flash("Choose a valid owner and account type.", category="error")
            return redirect(url_for("accounts.edit", account_number=account_number))
        account.owner_id = owner_id
        account.type_id = type_id
        account.account_name = request.form.get("account_name") or None
        db.session.commit()

        flash("Account Updated", category="success")
        return redirect(url_for("accounts.home"))

    customers = db.session.scalars(select(Customer).order_by(Customer.customer_name)).all()
    types = db.session.scalars(select(AccountType).order_by(AccountType.type_name)).all()
    return render_template("accounts/edit.html", account=account, customers=customers, types=types)



@accounts.route("/<int:account_number>/delete", methods=["POST"])
def delete(account_number):
    account = db.session.get(Account, account_number)

    # Prevent deleting a non existant account
    if account is None:
        abort(404)
    has_txns = db.session.scalars(select(Transaction).where(or_(Transaction.source_account==account_number, Transaction.destination_account==account_number)).limit(1)).first()

    # Prevent deleting an account with transactions
    if has_txns:
        flash("Can't delete an account that has transactions.", category="error")
    else:
        # Account exists and has no transactions, Delete from database
        db.session.delete(account)
        db.session.commit()
        flash("Account deleted", category='success')
    return redirect(url_for("accounts.home"))
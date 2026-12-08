from flask import Blueprint, render_template, request, flash, redirect, url_for
from . import db
from .models import Transaction, Account
from sqlalchemy import select, or_
from sqlalchemy.exc import SQLAlchemyError
transactions = Blueprint('transactions', __name__)


@transactions.route('/')
def home():
    return render_template("transactions/transactions.html")

@transactions.route('/create', methods=['GET','POST'])
def create():
    if request.method == "POST":
        kind = request.form.get("kind")
        src = request.form.get("source_account", type=int)
        dst = request.form.get("destination_account", type=int)
        amount_cents = request.form.get("amount_cents", type=int)

        # set src / dst to cash if there is no other account
        if kind == "deposit":
            src = "Cash"
        elif kind == "withdrawal":
            dst = "Cash"
        try: 
            locked = {}
            for num in sorted(n for n in (src, dst) if n is not None):
                locked[num] = db.session.get(Account, num, with_for_update=True)
            source = locked.get(src)
            dest = locked.get(dst)
            
            error = None

            # basic error handling
            if amount_cents is None or amount_cents <= 0:
                error = "Amount must be a positive whole number of cents."
            elif kind == "deposit" and dest is None:
                error = "Choose an account to deposit into."
            elif kind == "withdrawal" and source is None:
                error = "Choose an account to withdraw from."
            elif kind == "transfer" and (source is None or dest is None or src == dst):
                error = "Choose two different accounts."
            elif source is not None and source.balance_cents < amount_cents:
                error = "Insufficient funds."

            if error: 
                db.session.rollback() #release locks
                flash(error,category="error")
                return render_template(url_for("transactions.create"))

            # Update balances of source and destination accounts
            if source:
                source.balance_cents -= amount_cents
            if dest:
                dest.balance_cents += amount_cents

            # Add transaction to database
            db.session.add(Transaction(source_account=src, destination_account=dst, amount_cents=amount_cents))
            db.session.commit()
        except SQLAlchemyError:
            db.session.rollback()
            flash("Transaction failed, no changes were made", category="error")
            return render_template(url_for("transactions.create"))

        flash("Transaction recorded.", category="success")
        return render_template("transactions/form.html")

    accounts_list = db.session.scalars(select(Account).order_by(Account.account_number)).all()
    return render_template("transactions/form.html", accounts=accounts_list)

@transactions.route('/list')
def list():
    account_number = request.args.get("account", type=int)
    query = select(Transaction).order_by(Transaction.date_time.desc())
    if account_number is not None:
        query = query.where(or_(Transaction.source_account == account_number, Transaction.destination_account == account_number))
    txns = db.session.scalars(query).all()
        
    return render_template("transactions/list.html",txns=txns, account_number=account_number)
    
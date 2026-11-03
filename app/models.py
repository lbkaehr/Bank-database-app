from . import db
from sqlalchemy.sql import func


class Customer(db.Model):
    __tablename__ = "customers"
    customer_id = db.Column(db.Integer, primary_key=True)
    ssn = db.Column(db.String(9), unique=True, nullable=False)
    customer_name = db.Column(db.String(255), nullable=False)
    email = db.Column(db.String(255))
    phone = db.Column(db.String(15))

class Transaction(db.Model):
    __tablename__ = "transactions"
    transaction_id = db.Column(db.Integer, primary_key=True)
    source_account = db.Column(db.Integer, db.ForeignKey('accounts.account_number'),nullable=True)
    destination_account = db.Column(db.Integer, db.ForeignKey('accounts.account_number'),nullable=True)
    amount_cents = db.Column(db.BigInteger, nullable=False)
    date_time = db.Column(db.Date, default=func.now())


class Account(db.Model):
    __tablename__ = "accounts"
    account_number = db.Column(db.Integer, primary_key=True)
    owner_id = db.Column(db.Integer, db.ForeignKey('customers.customer_id'), nullable=False)
    type_id = db.Column(db.Integer, db.ForeignKey('account_types.type_id'), nullable=False)
    creation_date = db.Column(db.Date, server_default=func.current_date(), nullable=False)
    account_name = db.Column(db.String(255), nullable=True)
    balance_cents = db.Column(db.BigInteger, default=0, nullable=False)
    owner = db.relationship("Customer")
    account_type = db.relationship("AccountType")

class Card(db.Model):
    __tablename__ = "cards"
    card_number = db.Column(db.Integer, primary_key=True)
    account_number = db.Column(db.Integer, db.ForeignKey('accounts.account_number'), nullable=False)
    expiration_date = db.Column(db.Date, server_default=func.current_date(), nullable=False)


class AccountType(db.Model):
    __tablename__ = "account_types"
    type_id = db.Column(db.Integer, primary_key=True)
    type_name = db.Column(db.String(255), unique=True)


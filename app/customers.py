from flask import Blueprint, render_template, request, flash, redirect, url_for
from .models import Customer
from . import db
from sqlalchemy import select

customers = Blueprint('customers', __name__)

@customers.route('/')
def home():
    return render_template("customers/customers.html")


@customers.route('/create', methods=['GET','POST'])
def create():
    if request.method == 'POST':
        email=request.form.get('email')
        ssn=request.form.get('ssn')
        phone=request.form.get('phone')
        customer_name=request.form.get('customer_name')
        customer=Customer.query.filter_by(ssn=ssn).first()

        # Restrict customers to have different SSN's, name > 1 character, ssn > 1 digit
        if customer:
            flash('SSN in use. Customer already exists!', category='error')
        elif len(customer_name) < 2:
            flash('Customer Name must be greater than 1 character', category='error')
        elif len(ssn) < 2:
            flash('SSN must be larger than 1 character', category='error')
        else:
            #add customer to database
            new_customer=Customer(customer_name=customer_name, ssn=ssn, email=email, phone=phone)
            db.session.add(new_customer)
            db.session.commit()
            flash('Customer Created!', category='success')


    return render_template('customers/form.html')

@customers.route('/list')
def list():
    # Get rows for table and pass to customers/list.html
    rows = db.session.scalars(select(Customer).order_by(Customer.customer_name)).all()
    return render_template('customers/list.html', customers=rows)
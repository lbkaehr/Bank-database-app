from flask import Blueprint, render_template, request, flash, redirect, url_for
from . import db
from .models import Transaction
from sqlalchemy import select
transactions = Blueprint('transactions', __name__)


@transactions.route('/')
def home():
    return render_template("transactions/transactions.html")

@transactions.route('/create')
def create():
    return render_template("transactions/form.html")

@transactions.route('/list')
def list():
    return render_template("transactions/list.html")
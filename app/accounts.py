from flask import Blueprint, render_template, request, flash, redirect, url_for

accounts = Blueprint('accounts', __name__)

@accounts.route('/')
def home():
    return render_template("/accounts/accounts.html")

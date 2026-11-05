from flask import Blueprint, render_template, request, flash, redirect, url_for

views = Blueprint('views', __name__)

# Sets home blueprint for main page
@views.route('/')
def home():
    return render_template("home.html")

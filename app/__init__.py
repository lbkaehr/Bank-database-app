from flask import Flask
from .config import Config
from .extensions import db

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    db.init_app(app)

    from .views import views
    from .accounts import accounts
    from .customers import customers
    #from .reports import reports
    app.register_blueprint(accounts, url_prefix='/accounts')
    app.register_blueprint(customers, url_prefix='/customers')
    #app.register_blueprint(reports, url_prefix='/')
    app.register_blueprint(views, url_prefix='/')

    create_database(app)

    return app

def create_database(app):
    with app.app_context():
        db.create_all()
from flask import Flask
from .config import Config
from .extensions import db

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    db.init_app(app)

    # Import blueprints
    from .views import views
    from .accounts import accounts
    from .customers import customers
    from .transactions import transactions

    # Register Blueprints
    app.register_blueprint(accounts, url_prefix='/accounts')
    app.register_blueprint(customers, url_prefix='/customers')
    app.register_blueprint(transactions, url_prefix='/transactions')
    app.register_blueprint(views, url_prefix='/')

    create_database(app)

    return app

def create_database(app):
    with app.app_context():
        from .models import AccountType
        db.create_all()

        # Populates AccountType table on first database creation
        if db.session.query(AccountType).count() == 0:
            db.session.add_all([
                AccountType(type_id=1, type_name="Checking"),
                AccountType(type_id=2, type_name="Savings")
            ])
            db.session.commit()
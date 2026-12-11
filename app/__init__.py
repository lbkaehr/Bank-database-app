from flask import Flask
from .config import Config
from .extensions import db

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    db.init_app(app)
    enable_sqlite_transactions(app)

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

def enable_sqlite_transactions(app):
    from sqlalchemy import event
    with app.app_context():
        engine = db.engine
        if engine.dialect.name != "sqlite":
            return

        # Everytime the database gets a new connection
        @event.listens_for(engine, "connect")
        def _no_driver_transactions(dbapi_conn, _):
            dbapi_conn.isolation_level = None # Tell sqlite to stop starting transactions on its own

        # Everytime a new transaction starts
        @event.listens_for(engine, "begin")
        def _begin(conn):
            conn.exec_driver_sql("BEGIN IMMEDIATE") # Claim write lock as soon as transaction starts
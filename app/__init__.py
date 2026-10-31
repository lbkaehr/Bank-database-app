from flask import Flask
from .config import Config
from .extensions import db

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    db.init_app(app)

    from .accounts import accounts
    from .reports import reports
    app.register_blueprint(accounts)
    app.register_blueprint(reports)

    with app.app_context():
        from . import models
        db.create_all()

    return app
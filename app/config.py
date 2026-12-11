import os
from dotenv import load_dotenv
load_dotenv()

class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-only")
    SQLALCHEMY_DATABASE_URI = os.environ.get["DATABASE_URL", "sqlite:///bank.db"]
    # Locks the database
    SQLALCHEMY_ENGINE_OPTIONS = {"pool_pre_ping": True,"isolation_level": "SERIALIZABLE"}
    SQLALCHEMY_ECHO = True
    
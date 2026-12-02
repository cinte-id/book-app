from flask import Flask
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from .models import Base


def create_app(database_url="sqlite://", session_factory=None):
    app = Flask(__name__)
    engine = session_factory or create_engine(database_url, future=True)
    Base.metadata.create_all(engine)
    app.config["ENGINE"] = engine
    app.config["Session"] = sessionmaker(bind=engine, future=True)

    from .api import bp
    app.register_blueprint(bp)
    return app

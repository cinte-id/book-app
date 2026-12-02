import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app import create_app
from app.models import Base


@pytest.fixture()
def app():
    engine = create_engine("sqlite://", connect_args={"check_same_thread": False},
                           poolclass=StaticPool, future=True)
    Base.metadata.create_all(engine)
    application = create_app(session_factory=engine)
    application.config.update(TESTING=True)
    yield application


@pytest.fixture()
def session(app):
    Session = sessionmaker(bind=app.config["ENGINE"], future=True)
    s = Session()
    yield s
    s.close()


@pytest.fixture()
def client(app):
    return app.test_client()

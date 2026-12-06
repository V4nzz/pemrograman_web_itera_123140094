"""Inisialisasi SQLAlchemy engine, .env DB URL builder, dan integrasi session Pyramid."""

import os

from dotenv import load_dotenv
from sqlalchemy import engine_from_config
from sqlalchemy.engine import URL
from sqlalchemy.orm import configure_mappers, sessionmaker
import zope.sqlalchemy

# Import seluruh model agar mapper dan Alembic mengenali tabel dan relasinya
from .category import Category  # noqa: F401
from .menu_item import MenuItem  # noqa: F401

configure_mappers()


def get_database_url() -> URL:
    """Membaca kredensial PostgreSQL dari .env dan membangun SQLAlchemy URL yang aman."""
    load_dotenv()
    return URL.create(
        drivername='postgresql+psycopg2',
        username=os.getenv('DB_USER', 'postgres'),
        password=os.getenv('DB_PASSWORD', 'postgres'),
        host=os.getenv('DB_HOST', 'localhost'),
        port=int(os.getenv('DB_PORT', '5432')),
        database=os.getenv('DB_NAME', 'cafe_api_db'),
    )


def get_engine(settings: dict, prefix: str = 'sqlalchemy.'):
    """Membuat instance SQLAlchemy engine dari dictionary konfigurasi."""
    return engine_from_config(settings, prefix)


def get_session_factory(engine):
    """Membuat sessionmaker factory terikat dengan engine database."""
    factory = sessionmaker()
    factory.configure(bind=engine)
    return factory


def get_tm_session(session_factory, transaction_manager):
    """Mengembalikan SQLAlchemy session yang terhubung dengan zope.sqlalchemy."""
    dbsession = session_factory()
    zope.sqlalchemy.register(dbsession, transaction_manager=transaction_manager)
    return dbsession


def includeme(config) -> None:
    """Mengonfigurasi pyramid_tm, pyramid_retry, dan request.dbsession pada Pyramid."""
    settings = config.get_settings()
    settings['tm.manager_hook'] = 'pyramid_tm.explicit_manager'

    config.include('pyramid_tm')
    config.include('pyramid_retry')

    engine = settings.get('dbengine') or get_engine(settings)
    session_factory = get_session_factory(engine)
    config.registry['dbsession_factory'] = session_factory

    config.add_request_method(
        lambda request: get_tm_session(session_factory, request.tm),
        'dbsession',
        reify=True,
    )


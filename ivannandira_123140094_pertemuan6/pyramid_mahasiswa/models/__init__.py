"""Inisialisasi koneksi SQLAlchemy, session manager, dan registrasi model."""

from sqlalchemy import engine_from_config
from sqlalchemy.orm import configure_mappers, sessionmaker
import zope.sqlalchemy

# Import seluruh model sebelum configure_mappers agar terdeteksi SQLAlchemy & Alembic
from .mahasiswa import Mahasiswa  # noqa: F401
from .matakuliah import Matakuliah  # noqa: F401

configure_mappers()


def get_engine(settings: dict, prefix: str = 'sqlalchemy.'):
    """Membuat SQLAlchemy engine dari konfigurasi file .ini.

    Args:
        settings (dict): Dictionary konfigurasi aplikasi.
        prefix (str): Awalan kunci konfigurasi SQLAlchemy.

    Returns:
        Engine: Instance SQLAlchemy engine.
    """
    return engine_from_config(settings, prefix)


def get_session_factory(engine):
    """Membuat sessionmaker factory yang terikat dengan engine.

    Args:
        engine: SQLAlchemy database engine.

    Returns:
        sessionmaker: Factory session SQLAlchemy.
    """
    factory = sessionmaker()
    factory.configure(bind=engine)
    return factory


def get_tm_session(session_factory, transaction_manager):
    """Mengambil sesi database yang terintegrasi dengan zope.sqlalchemy dan pyramid_tm.

    Args:
        session_factory: Session factory SQLAlchemy.
        transaction_manager: Transaction manager dari request Pyramid.

    Returns:
        Session: Sesi database aktif yang dikelola otomatis per request.
    """
    dbsession = session_factory()
    zope.sqlalchemy.register(dbsession, transaction_manager=transaction_manager)
    return dbsession


def includeme(config) -> None:
    """Mengaktifkan pyramid_tm, pyramid_retry, dan request.dbsession pada aplikasi."""
    settings = config.get_settings()
    settings['tm.manager_hook'] = 'pyramid_tm.explicit_manager'

    config.include('pyramid_tm')
    config.include('pyramid_retry')

    session_factory = get_session_factory(get_engine(settings))
    config.registry['dbsession_factory'] = session_factory

    config.add_request_method(
        lambda request: get_tm_session(session_factory, request.tm),
        'dbsession',
        reify=True,
    )


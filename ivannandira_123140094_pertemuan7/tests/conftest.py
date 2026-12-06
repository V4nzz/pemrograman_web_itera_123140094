"""Fixture pytest untuk mengisolasi database SQLite in-memory per sesi pengujian."""

import pytest
from sqlalchemy import create_engine, event
from sqlalchemy.pool import StaticPool
import transaction
import webtest

from cafe_api import main
from cafe_api.models import Category, MenuItem, get_session_factory, get_tm_session
from cafe_api.models.meta import Base


@pytest.fixture
def dbengine():
    """Membuat SQLite in-memory engine dengan StaticPool dan Foreign Key aktif."""
    engine = create_engine(
        'sqlite:///:memory:',
        connect_args={'check_same_thread': False},
        poolclass=StaticPool,
    )

    @event.listens_for(engine, 'connect')
    def _enable_sqlite_fk(dbapi_conn, _connection_record):
        cursor = dbapi_conn.cursor()
        cursor.execute('PRAGMA foreign_keys=ON')
        cursor.close()

    Base.metadata.create_all(engine)
    yield engine
    Base.metadata.drop_all(engine)
    engine.dispose()


@pytest.fixture
def dbsession(dbengine):
    """Menyediakan sesi database SQLAlchemy terkelola untuk pengujian model/service."""
    session_factory = get_session_factory(dbengine)
    with transaction.manager:
        session = get_tm_session(session_factory, transaction.manager)
        yield session


@pytest.fixture
def testapp(dbengine):
    """Menyediakan instance WebTest dengan 2 kategori & 2 menu item awal."""
    session_factory = get_session_factory(dbengine)
    with transaction.manager:
        session = get_tm_session(session_factory, transaction.manager)
        cat_brew = Category(
            name='Manual Brew',
            slug='manual-brew',
            description='Kopi seduh manual',
        )
        cat_pastry = Category(
            name='Pastry',
            slug='pastry',
            description='Roti panggang',
        )
        session.add_all([cat_brew, cat_pastry])
        session.flush()

        session.add_all(
            [
                MenuItem(
                    name='V60 Gayo Wine',
                    sku='BREW-001',
                    description='Pour-over Gayo',
                    price=28000.0,
                    stock=10,
                    category_id=cat_brew.id,
                ),
                MenuItem(
                    name='Butter Croissant',
                    sku='PST-001',
                    description='Croissant renyah',
                    price=22000.0,
                    stock=15,
                    category_id=cat_pastry.id,
                ),
            ]
        )

    app = main(
        {'__file__': 'testing.ini'},
        **{
            'sqlalchemy.url': 'sqlite:///:memory:',
            'dbengine': dbengine,
            'tm.manager_hook': 'pyramid_tm.explicit_manager',
        },
    )
    return webtest.TestApp(app)


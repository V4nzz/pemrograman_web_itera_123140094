"""Konfigurasi Alembic environment yang memisahkan database testing dan dev PostgreSQL."""

from alembic import context
from pyramid.paster import get_appsettings, setup_logging
from sqlalchemy import engine_from_config

from cafe_api.models import get_database_url
from cafe_api.models.meta import Base

config = context.config


def _resolve_sqlalchemy_url(config_file_name: str | None, settings: dict):
    """Memilih URL database untuk Alembic: SQLite untuk testing, atau .env PostgreSQL untuk dev."""
    configured_url = settings.get('sqlalchemy.url') or config.get_main_option(
        'sqlalchemy.url'
    )
    if config_file_name and 'testing' in config_file_name.lower():
        return configured_url
    if configured_url and str(configured_url).lower().startswith('sqlite'):
        return configured_url
    return get_database_url()


if config.config_file_name:
    setup_logging(config.config_file_name)
    settings = get_appsettings(config.config_file_name)
else:
    settings = {}

target_metadata = Base.metadata


def run_migrations_offline() -> None:
    """Menjalankan migrasi Alembic dalam mode offline."""
    url = _resolve_sqlalchemy_url(config.config_file_name, settings)
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={'paramstyle': 'named'},
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    """Menjalankan migrasi Alembic dalam mode online terhadap database target."""
    url = _resolve_sqlalchemy_url(config.config_file_name, settings)
    engine_settings = dict(settings)
    engine_settings['sqlalchemy.url'] = url
    connectable = engine_from_config(engine_settings, prefix='sqlalchemy.')

    with connectable.connect() as connection:
        context.configure(connection=connection, target_metadata=target_metadata)

        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()


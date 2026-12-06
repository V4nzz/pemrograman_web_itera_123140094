"""Konfigurasi lingkungan migrasi Alembic untuk pyramid_mahasiswa."""

from alembic import context
from pyramid.paster import get_appsettings, setup_logging
from sqlalchemy import engine_from_config

from pyramid_mahasiswa.models.meta import Base

config = context.config

if config.config_file_name:
    setup_logging(config.config_file_name)
    settings = get_appsettings(config.config_file_name)
else:
    settings = {}

target_metadata = Base.metadata


def run_migrations_offline() -> None:
    """Menjalankan migrasi Alembic dalam mode offline."""
    url = settings.get('sqlalchemy.url') or config.get_main_option('sqlalchemy.url')
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={'paramstyle': 'named'},
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    """Menjalankan migrasi Alembic dalam mode online dengan koneksi database."""
    engine_settings = dict(settings) if settings else {
        'sqlalchemy.url': config.get_main_option('sqlalchemy.url')
    }
    connectable = engine_from_config(engine_settings, prefix='sqlalchemy.')

    with connectable.connect() as connection:
        context.configure(connection=connection, target_metadata=target_metadata)

        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()


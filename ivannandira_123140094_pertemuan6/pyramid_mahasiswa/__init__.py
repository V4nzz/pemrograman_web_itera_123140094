"""Entry point aplikasi WSGI Pyramid pyramid_mahasiswa."""

from pyramid.config import Configurator


def main(global_config, **settings):
    """Membuat dan mengembalikan aplikasi WSGI Pyramid yang sudah terkonfigurasi.

    Args:
        global_config (dict): Konfigurasi global dari PasteDeploy.
        **settings: Pengaturan aplikasi dari file .ini.

    Returns:
        WSGI application: Aplikasi WSGI Pyramid siap dijalankan.
    """
    with Configurator(settings=settings) as config:
        config.include('.models')
        config.include('.routes')
        config.scan()
    return config.make_wsgi_app()


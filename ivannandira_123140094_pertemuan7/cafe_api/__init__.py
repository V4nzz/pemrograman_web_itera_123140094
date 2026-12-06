"""Entry point aplikasi RESTful API cafe_api berbasis Pyramid."""

from pyramid.config import Configurator
from pyramid.events import NewResponse
from pyramid.renderers import JSON

from .models import get_database_url


def _is_testing_env(global_config: dict, settings: dict) -> bool:
    """Memeriksa apakah aplikasi berjalan dalam lingkungan testing agar DB uji terisolasi."""
    config_uri = str(global_config.get('__file__', '')).lower()
    sa_url = str(settings.get('sqlalchemy.url', '')).lower()
    return (
        'testing' in config_uri
        or 'dbengine' in settings
        or sa_url.startswith('sqlite')
        or ':memory:' in sa_url
    )


def add_cors_headers_response_callback(event: NewResponse) -> None:
    """Menyisipkan header CORS langsung pada setiap respons HTTP Pyramid."""
    event.response.headers.update(
        {
            'Access-Control-Allow-Origin': '*',
            'Access-Control-Allow-Methods': 'POST,GET,DELETE,PUT,OPTIONS',
            'Access-Control-Allow-Headers': 'Origin, Content-Type, Accept, Authorization',
            'Access-Control-Allow-Credentials': 'true',
            'Access-Control-Max-Age': '1728000',
        }
    )


def main(global_config: dict, **settings):
    """Membuat dan mengembalikan aplikasi WSGI Pyramid yang siap melayani request."""
    if not _is_testing_env(global_config, settings):
        settings['sqlalchemy.url'] = get_database_url()

    with Configurator(settings=settings) as config:
        config.add_renderer('json', JSON(indent=4))
        config.add_subscriber(add_cors_headers_response_callback, NewResponse)
        config.add_route('cors', '/{path:.*}', request_method='OPTIONS')
        config.include('.models')
        config.include('.routes')
        config.scan('.views')
    return config.make_wsgi_app()


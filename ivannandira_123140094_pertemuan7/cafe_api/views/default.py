"""View root endpoint yang mengembalikan status layanan dan daftar endpoint API."""

from pyramid.view import view_config


@view_config(route_name='home', renderer='json')
def home_view(request) -> dict:
    """Mengembalikan informasi status BrewBase API beserta daftar endpoint v1."""
    return {
        'status': 'ok',
        'service': 'BrewBase Cafe API',
        'endpoints': {
            'categories': '/api/v1/categories',
            'menu_items': '/api/v1/menu-items',
        },
    }


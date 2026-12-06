"""Konfigurasi rute URL Dispatch untuk layanan RESTful API cafe_api."""


def includeme(config) -> None:
    """Mendaftarkan rute endpoint versi 1 untuk Category dan MenuItem."""
    config.add_route('home', '/')
    config.add_route('api_v1.categories', '/api/v1/categories')
    config.add_route('api_v1.category', r'/api/v1/categories/{id:\d+}')
    config.add_route('api_v1.menu_items', '/api/v1/menu-items')
    config.add_route('api_v1.menu_item', r'/api/v1/menu-items/{id:\d+}')


"""Paket view controllers untuk endpoint RESTful API cafe_api."""

from .category import (
    category_create,
    category_delete,
    category_detail,
    category_list,
    category_update,
)
from .cors import cors_options_view
from .default import home_view
from .menu_item import (
    menu_item_create,
    menu_item_delete,
    menu_item_detail,
    menu_item_list,
    menu_item_update,
)
from .notfound import notfound_view

__all__ = [
    'home_view',
    'cors_options_view',
    'notfound_view',
    'category_list',
    'category_create',
    'category_detail',
    'category_update',
    'category_delete',
    'menu_item_list',
    'menu_item_create',
    'menu_item_detail',
    'menu_item_update',
    'menu_item_delete',
]


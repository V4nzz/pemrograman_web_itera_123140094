"""View controller CRUD untuk resource MenuItem (/api/v1/menu-items)."""

from marshmallow import ValidationError
from pyramid.httpexceptions import HTTPBadRequest, HTTPNoContent, HTTPNotFound
from pyramid.view import view_config

from ..schemas import MenuItemCreateSchema, MenuItemSchema, MenuItemUpdateSchema
from ..services import CategoryService, MenuItemService


def _get_json_payload(request) -> dict | None:
    """Mem-parsing body request menjadi dictionary JSON jika valid."""
    try:
        payload = request.json_body
        return payload if isinstance(payload, dict) else None
    except ValueError:
        return None


@view_config(route_name='api_v1.menu_items', request_method='GET', renderer='json')
def menu_item_list(request) -> dict:
    """Mengembalikan seluruh daftar menu item aktif, mendukung filter query ?category_id=."""
    category_id_param = request.params.get('category_id')
    category_id = None
    if category_id_param is not None:
        try:
            category_id = int(category_id_param)
        except ValueError:
            return HTTPBadRequest(
                json_body={'error': 'Parameter query category_id harus berupa angka.'}
            )

    items = MenuItemService.get_all_menu_items(
        request.dbsession, category_id=category_id
    )
    return {'menu_items': MenuItemSchema(many=True).dump(items)}


@view_config(route_name='api_v1.menu_items', request_method='POST', renderer='json')
def menu_item_create(request):
    """Menambahkan menu item baru dengan validasi Marshmallow, SKU unik, dan kategori aktif."""
    json_data = _get_json_payload(request)
    if json_data is None:
        return HTTPBadRequest(
            json_body={'error': 'Body request harus berupa JSON object yang valid.'}
        )

    try:
        data = MenuItemCreateSchema().load(json_data)
    except ValidationError as err:
        return HTTPBadRequest(json_body={'errors': err.messages})

    category = CategoryService.get_category_by_id(
        request.dbsession, data['category_id']
    )
    if category is None or not category.is_active:
        return HTTPBadRequest(
            json_body={
                'errors': {'category_id': ['Kategori tidak ditemukan atau tidak aktif.']}
            }
        )

    if MenuItemService.get_menu_item_by_sku(request.dbsession, data['sku']):
        return HTTPBadRequest(
            json_body={'errors': {'sku': ['SKU menu item sudah terdaftar.']}}
        )

    item = MenuItemService.create_menu_item(request.dbsession, data)
    request.response.status = 201
    return {'menu_item': MenuItemSchema().dump(item)}


@view_config(route_name='api_v1.menu_item', request_method='GET', renderer='json')
def menu_item_detail(request):
    """Mengembalikan detail satu menu item beserta informasi kategori induknya."""
    item_id = int(request.matchdict['id'])
    item = MenuItemService.get_menu_item_by_id(request.dbsession, item_id)
    if item is None or not item.is_active:
        return HTTPNotFound(json_body={'error': 'Menu item tidak ditemukan.'})

    return {'menu_item': MenuItemSchema().dump(item)}


@view_config(route_name='api_v1.menu_item', request_method='PUT', renderer='json')
def menu_item_update(request):
    """Memperbarui data menu item secara parsial termasuk pemindahan kategori bila valid."""
    item_id = int(request.matchdict['id'])
    item = MenuItemService.get_menu_item_by_id(request.dbsession, item_id)
    if item is None or not item.is_active:
        return HTTPNotFound(json_body={'error': 'Menu item tidak ditemukan.'})

    json_data = _get_json_payload(request)
    if json_data is None:
        return HTTPBadRequest(
            json_body={'error': 'Body request harus berupa JSON object yang valid.'}
        )

    try:
        data = MenuItemUpdateSchema().load(json_data)
    except ValidationError as err:
        return HTTPBadRequest(json_body={'errors': err.messages})

    if 'category_id' in data:
        category = CategoryService.get_category_by_id(
            request.dbsession, data['category_id']
        )
        if category is None or not category.is_active:
            return HTTPBadRequest(
                json_body={
                    'errors': {
                        'category_id': ['Kategori tidak ditemukan atau tidak aktif.']
                    }
                }
            )

    updated = MenuItemService.update_menu_item(request.dbsession, item, data)
    return {'menu_item': MenuItemSchema().dump(updated)}


@view_config(route_name='api_v1.menu_item', request_method='DELETE')
def menu_item_delete(request):
    """Melakukan soft delete pada menu item berdasarkan ID."""
    item_id = int(request.matchdict['id'])
    item = MenuItemService.get_menu_item_by_id(request.dbsession, item_id)
    if item is None or not item.is_active:
        return HTTPNotFound(json_body={'error': 'Menu item tidak ditemukan.'})

    MenuItemService.delete_menu_item(request.dbsession, item)
    return HTTPNoContent()


"""View controller CRUD untuk resource Category (/api/v1/categories)."""

from marshmallow import ValidationError
from pyramid.httpexceptions import HTTPBadRequest, HTTPNoContent, HTTPNotFound
from pyramid.view import view_config

from ..schemas import CategoryCreateSchema, CategorySchema, CategoryUpdateSchema
from ..services import CategoryService


def _get_json_payload(request) -> dict | None:
    """Mem-parsing body request menjadi dictionary JSON jika valid."""
    try:
        payload = request.json_body
        return payload if isinstance(payload, dict) else None
    except ValueError:
        return None


@view_config(route_name='api_v1.categories', request_method='GET', renderer='json')
def category_list(request) -> dict:
    """Mengembalikan seluruh daftar kategori aktif beserta jumlahnya."""
    categories = CategoryService.get_all_categories(request.dbsession)
    return {'categories': CategorySchema(many=True).dump(categories)}


@view_config(route_name='api_v1.categories', request_method='POST', renderer='json')
def category_create(request):
    """Membuat kategori baru setelah validasi Marshmallow dan cek keunikan nama/slug."""
    json_data = _get_json_payload(request)
    if json_data is None:
        return HTTPBadRequest(
            json_body={'error': 'Body request harus berupa JSON object yang valid.'}
        )

    try:
        data = CategoryCreateSchema().load(json_data)
    except ValidationError as err:
        return HTTPBadRequest(json_body={'errors': err.messages})

    if CategoryService.get_category_by_name(request.dbsession, data['name']):
        return HTTPBadRequest(
            json_body={'errors': {'name': ['Nama kategori sudah terdaftar.']}}
        )

    if CategoryService.get_category_by_slug(request.dbsession, data['slug']):
        return HTTPBadRequest(
            json_body={'errors': {'slug': ['Slug kategori sudah digunakan.']}}
        )

    category = CategoryService.create_category(request.dbsession, data)
    request.response.status = 201
    return {'category': CategorySchema().dump(category)}


@view_config(route_name='api_v1.category', request_method='GET', renderer='json')
def category_detail(request):
    """Mengembalikan detail satu kategori beserta item menu aktif di dalamnya."""
    category_id = int(request.matchdict['id'])
    category = CategoryService.get_category_by_id(request.dbsession, category_id)
    if category is None or not category.is_active:
        return HTTPNotFound(json_body={'error': 'Kategori tidak ditemukan.'})

    return {'category': CategorySchema().dump(category)}


@view_config(route_name='api_v1.category', request_method='PUT', renderer='json')
def category_update(request):
    """Memperbarui data kategori yang ada secara parsial."""
    category_id = int(request.matchdict['id'])
    category = CategoryService.get_category_by_id(request.dbsession, category_id)
    if category is None or not category.is_active:
        return HTTPNotFound(json_body={'error': 'Kategori tidak ditemukan.'})

    json_data = _get_json_payload(request)
    if json_data is None:
        return HTTPBadRequest(
            json_body={'error': 'Body request harus berupa JSON object yang valid.'}
        )

    try:
        data = CategoryUpdateSchema().load(json_data)
    except ValidationError as err:
        return HTTPBadRequest(json_body={'errors': err.messages})

    if 'name' in data and data['name'] != category.name:
        if CategoryService.get_category_by_name(request.dbsession, data['name']):
            return HTTPBadRequest(
                json_body={'errors': {'name': ['Nama kategori sudah terdaftar.']}}
            )

    if 'slug' in data and data['slug'] != category.slug:
        if CategoryService.get_category_by_slug(request.dbsession, data['slug']):
            return HTTPBadRequest(
                json_body={'errors': {'slug': ['Slug kategori sudah digunakan.']}}
            )

    updated = CategoryService.update_category(request.dbsession, category, data)
    return {'category': CategorySchema().dump(updated)}


@view_config(route_name='api_v1.category', request_method='DELETE')
def category_delete(request):
    """Menonaktifkan kategori (soft delete) dengan menjaga integritas relasi item aktif."""
    category_id = int(request.matchdict['id'])
    category = CategoryService.get_category_by_id(request.dbsession, category_id)
    if category is None or not category.is_active:
        return HTTPNotFound(json_body={'error': 'Kategori tidak ditemukan.'})

    try:
        CategoryService.delete_category(request.dbsession, category)
    except ValueError as err:
        return HTTPBadRequest(json_body={'error': str(err)})

    return HTTPNoContent()


"""Unit dan functional tests untuk relasi ORM, Marshmallow, dan endpoint CRUD cafe_api."""

from cafe_api.models import Category, MenuItem


def test_category_menu_item_relationship(dbsession):
    """Memastikan relasi One-to-Many Category <-> MenuItem bekerja dua arah."""
    cat = Category(name='Signature Drink', slug='signature-drink')
    dbsession.add(cat)
    dbsession.flush()

    item = MenuItem(
        name='Es Kopi Susu Gula Aren',
        sku='SIG-001',
        price=24000.0,
        stock=25,
        category_id=cat.id,
    )
    dbsession.add(item)
    dbsession.flush()
    dbsession.refresh(cat)

    assert item.category.id == cat.id
    assert len(cat.items) == 1
    assert cat.items[0].sku == 'SIG-001'


def test_home_endpoint(testapp):
    """Menguji endpoint root GET / mengembalikan status 200 dan daftar endpoint."""
    res = testapp.get('/', status=200)
    assert res.json['status'] == 'ok'
    assert res.json['endpoints']['categories'] == '/api/v1/categories'
    assert res.json['endpoints']['menu_items'] == '/api/v1/menu-items'


def test_categories_crud_endpoints(testapp):
    """Menguji siklus CRUD lengkap endpoint /api/v1/categories."""
    res_list = testapp.get('/api/v1/categories', status=200)
    assert len(res_list.json['categories']) == 2

    res_create = testapp.post_json(
        '/api/v1/categories',
        {
            'name': 'Non Coffee',
            'slug': 'non-coffee',
            'description': 'Minuman teh, matcha, dan cokelat.',
        },
        status=201,
    )
    cat_id = res_create.json['category']['id']
    assert res_create.json['category']['slug'] == 'non-coffee'

    res_detail = testapp.get(f'/api/v1/categories/{cat_id}', status=200)
    assert res_detail.json['category']['name'] == 'Non Coffee'
    assert res_detail.json['category']['items'] == []

    res_update = testapp.put_json(
        f'/api/v1/categories/{cat_id}',
        {'name': 'Non-Coffee Drinks'},
        status=200,
    )
    assert res_update.json['category']['name'] == 'Non-Coffee Drinks'

    testapp.delete(f'/api/v1/categories/{cat_id}', status=204)
    testapp.get(f'/api/v1/categories/{cat_id}', status=404)


def test_category_validation_and_duplicate_slug(testapp):
    """Memastikan Marshmallow dan service menolak input kategori invalid atau duplikat."""
    res_bad = testapp.post_json(
        '/api/v1/categories',
        {'name': 'A', 'slug': 'Invalid Slug!'},
        status=400,
    )
    assert 'name' in res_bad.json['errors']
    assert 'slug' in res_bad.json['errors']

    res_dup = testapp.post_json(
        '/api/v1/categories',
        {'name': 'Kategori Baru', 'slug': 'manual-brew'},
        status=400,
    )
    assert 'slug' in res_dup.json['errors']


def test_category_delete_blocked_when_has_active_items(testapp):
    """Kategori dengan menu item aktif tidak boleh dihapus demi integritas relasi."""
    res = testapp.delete('/api/v1/categories/1', status=400)
    assert 'masih memiliki menu item aktif' in res.json['error']


def test_menu_items_crud_and_filter_by_category(testapp):
    """Menguji siklus CRUD lengkap dan filter ?category_id pada /api/v1/menu-items."""
    res_filtered = testapp.get('/api/v1/menu-items?category_id=1', status=200)
    assert len(res_filtered.json['menu_items']) == 1
    assert res_filtered.json['menu_items'][0]['category']['slug'] == 'manual-brew'

    res_create = testapp.post_json(
        '/api/v1/menu-items',
        {
            'name': 'Kalita Wave Flores',
            'sku': 'BREW-002',
            'description': 'Seduh Kalita Wave beans Flores Bajawa',
            'price': 32000.0,
            'stock': 12,
            'category_id': 1,
        },
        status=201,
    )
    item_id = res_create.json['menu_item']['id']
    assert res_create.json['menu_item']['category']['name'] == 'Manual Brew'

    res_detail = testapp.get(f'/api/v1/menu-items/{item_id}', status=200)
    assert res_detail.json['menu_item']['sku'] == 'BREW-002'

    res_update = testapp.put_json(
        f'/api/v1/menu-items/{item_id}',
        {'price': 34000.0, 'stock': 8, 'category_id': 2},
        status=200,
    )
    assert res_update.json['menu_item']['price'] == 34000.0
    assert res_update.json['menu_item']['category']['slug'] == 'pastry'

    testapp.delete(f'/api/v1/menu-items/{item_id}', status=204)
    testapp.get(f'/api/v1/menu-items/{item_id}', status=404)


def test_menu_item_validation_errors(testapp):
    """Memastikan Marshmallow dan service menolak price <= 0, stock < 0, SKU duplikat, dan FK invalid."""
    res_bad_num = testapp.post_json(
        '/api/v1/menu-items',
        {
            'name': 'Espresso',
            'sku': 'ESP-999',
            'price': 0,
            'stock': -5,
            'category_id': 1,
        },
        status=400,
    )
    assert 'price' in res_bad_num.json['errors']
    assert 'stock' in res_bad_num.json['errors']

    res_missing_cat = testapp.post_json(
        '/api/v1/menu-items',
        {
            'name': 'Espresso',
            'sku': 'ESP-999',
            'price': 18000,
            'stock': 10,
            'category_id': 999,
        },
        status=400,
    )
    assert 'category_id' in res_missing_cat.json['errors']

    res_dup_sku = testapp.post_json(
        '/api/v1/menu-items',
        {
            'name': 'V60 Duplicate',
            'sku': 'BREW-001',
            'price': 25000,
            'stock': 5,
            'category_id': 1,
        },
        status=400,
    )
    assert 'sku' in res_dup_sku.json['errors']


def test_cors_preflight_and_headers(testapp):
    """Memastikan header CORS dan preflight OPTIONS berfungsi."""
    res_opt = testapp.options('/api/v1/categories', status=200)
    assert res_opt.headers.get('Access-Control-Allow-Origin') == '*'

    res_get = testapp.get('/api/v1/menu-items', status=200)
    assert res_get.headers.get('Access-Control-Allow-Origin') == '*'


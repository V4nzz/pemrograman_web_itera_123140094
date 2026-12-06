"""Skrip CLI untuk mengisi data awal Category dan MenuItem secara idempotent."""

import argparse
import sys

from pyramid.paster import bootstrap, setup_logging
from sqlalchemy.exc import OperationalError

from ..models import Category, MenuItem


def setup_models(dbsession) -> None:
    """Menyisipkan 3 kategori dan 5 item menu berelasi jika belum ada di database."""
    initial_categories = [
        {
            'name': 'Manual Brew',
            'slug': 'manual-brew',
            'description': 'Sajian kopi seduh manual metode pour-over dan immersion.',
        },
        {
            'name': 'Espresso Based',
            'slug': 'espresso-based',
            'description': 'Minuman berbasis espresso klasik dan susu.',
        },
        {
            'name': 'Pastry',
            'slug': 'pastry',
            'description': 'Roti dan kue pendamping kopi panggang segar.',
        },
    ]

    slug_to_category = {}
    for cat_data in initial_categories:
        existing = (
            dbsession.query(Category)
            .filter(Category.slug == cat_data['slug'])
            .first()
        )
        if existing is None:
            existing = Category(**cat_data)
            dbsession.add(existing)
            dbsession.flush()
        slug_to_category[cat_data['slug']] = existing

    initial_items = [
        {
            'name': 'V60 Gayo Wine',
            'sku': 'BREW-001',
            'description': 'Single origin Aceh Gayo proses winey seduh V60.',
            'price': 28000.0,
            'stock': 20,
            'category_slug': 'manual-brew',
        },
        {
            'name': 'Japanese Iced Coffee',
            'sku': 'BREW-002',
            'description': 'Filter coffee dingin dengan aroma citrus segar.',
            'price': 30000.0,
            'stock': 15,
            'category_slug': 'manual-brew',
        },
        {
            'name': 'Cafe Latte',
            'sku': 'ESP-001',
            'description': 'Double shot espresso dengan steamed milk lembut.',
            'price': 26000.0,
            'stock': 30,
            'category_slug': 'espresso-based',
        },
        {
            'name': 'Flat White',
            'sku': 'ESP-002',
            'description': 'Espresso seimbang dengan microfoam tipis.',
            'price': 27000.0,
            'stock': 25,
            'category_slug': 'espresso-based',
        },
        {
            'name': 'Butter Croissant',
            'sku': 'PST-001',
            'description': 'Croissant renyah berlapis mentega Prancis.',
            'price': 22000.0,
            'stock': 18,
            'category_slug': 'pastry',
        },
    ]

    for item_data in initial_items:
        sku_exists = (
            dbsession.query(MenuItem)
            .filter(MenuItem.sku == item_data['sku'])
            .first()
        )
        if sku_exists is None:
            payload = {k: v for k, v in item_data.items() if k != 'category_slug'}
            payload['category_id'] = slug_to_category[item_data['category_slug']].id
            dbsession.add(MenuItem(**payload))


def parse_args(argv):
    """Mem-parsing argumen opsional path berkas konfigurasi .ini."""
    parser = argparse.ArgumentParser()
    parser.add_argument(
        'config_uri',
        nargs='?',
        default='development.ini',
        help='Configuration file, default: development.ini',
    )
    return parser.parse_args(argv[1:])


def main(argv=None) -> None:
    """Entry point skrip seeding database."""
    if argv is None:
        argv = sys.argv
    args = parse_args(argv)
    setup_logging(args.config_uri)

    env = bootstrap(args.config_uri)
    try:
        with env['request'].tm:
            setup_models(env['request'].dbsession)
        print('Seeding data awal Category (3) dan MenuItem (5) berhasil!')
    except OperationalError:
        print(
            'Gagal terhubung ke database.\n'
            'Pastikan PostgreSQL berjalan, .env benar, dan migrasi Alembic sudah dijalankan.'
        )
        raise
    finally:
        env['closer']()


if __name__ == '__main__':
    main()


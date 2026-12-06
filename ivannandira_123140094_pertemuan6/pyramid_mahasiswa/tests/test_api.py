"""Functional tests CRUD Mahasiswa dan Matakuliah menggunakan WebTest dan pytest."""

import pytest
import transaction
import webtest

from pyramid_mahasiswa import main
from pyramid_mahasiswa.models import get_engine, get_session_factory, get_tm_session
from pyramid_mahasiswa.models.meta import Base
from pyramid_mahasiswa.scripts.initialize_db import setup_models


@pytest.fixture
def testapp():
    """Menyiapkan aplikasi WSGI WebTest terisolasi dengan database SQLite in-memory."""
    settings = {
        'sqlalchemy.url': 'sqlite:///:memory:',
        'tm.manager_hook': 'pyramid_tm.explicit_manager',
    }
    app = main({}, **settings)
    engine = get_engine(settings)

    # Gunakan StaticPool behavior via engine dari registry aplikasi agar :memory: konsisten
    session_factory = app.registry['dbsession_factory']
    bound_engine = session_factory.kw['bind']
    Base.metadata.create_all(bound_engine)

    with transaction.manager:
        dbsession = get_tm_session(session_factory, transaction.manager)
        setup_models(dbsession)

    yield webtest.TestApp(app)

    Base.metadata.drop_all(bound_engine)
    bound_engine.dispose()
    engine.dispose()


def test_mahasiswa_crud_flow(testapp):
    """Menguji seluruh operasi GET, POST, PUT, DELETE, 400, dan 404 pada /api/mahasiswa."""
    res_list = testapp.get('/api/mahasiswa', status=200)
    assert len(res_list.json['mahasiswas']) == 2

    res_create = testapp.post_json(
        '/api/mahasiswa',
        {
            'nim': '123140094',
            'nama': 'Ivan Nandira Mangunang',
            'jurusan': 'Teknik Informatika',
            'tanggal_lahir': '2005-03-14',
            'alamat': 'Lampung Selatan',
        },
        status=200,
    )
    created_id = res_create.json['mahasiswa']['id']
    assert res_create.json['mahasiswa']['nim'] == '123140094'

    # Validasi field wajib kosong mengembalikan 400
    testapp.post_json(
        '/api/mahasiswa',
        {'nama': 'Tanpa NIM', 'jurusan': 'Informatika'},
        status=400,
    )

    res_update = testapp.put_json(
        f'/api/mahasiswa/{created_id}',
        {'alamat': 'Bandar Lampung'},
        status=200,
    )
    assert res_update.json['mahasiswa']['alamat'] == 'Bandar Lampung'

    testapp.delete(f'/api/mahasiswa/{created_id}', status=200)
    testapp.get(f'/api/mahasiswa/{created_id}', status=404)


def test_matakuliah_crud_and_validation(testapp):
    """Menguji seluruh operasi CRUD serta validasi sks/semester positif pada /api/matakuliah."""
    res_list = testapp.get('/api/matakuliah', status=200)
    assert len(res_list.json['matakuliah']) == 4

    res_detail = testapp.get('/api/matakuliah/1', status=200)
    assert res_detail.json['matakuliah']['kode_mk'] == 'IF2110'

    # Validasi sks <= 0, semester <= 0, dan boolean ditolak 400
    testapp.post_json(
        '/api/matakuliah',
        {'kode_mk': 'IF4001', 'nama_mk': 'AI', 'sks': 0, 'semester': 5},
        status=400,
    )
    testapp.post_json(
        '/api/matakuliah',
        {'kode_mk': 'IF4001', 'nama_mk': 'AI', 'sks': 3, 'semester': -1},
        status=400,
    )
    testapp.post_json(
        '/api/matakuliah',
        {'kode_mk': 'IF4001', 'nama_mk': 'AI', 'sks': True, 'semester': 5},
        status=400,
    )

    res_create = testapp.post_json(
        '/api/matakuliah',
        {
            'kode_mk': 'IF3210',
            'nama_mk': 'Pemrograman Aplikasi Web',
            'sks': 3,
            'semester': 6,
        },
        status=200,
    )
    mk_id = res_create.json['matakuliah']['id']
    assert res_create.json['matakuliah']['sks'] == 3

    res_update = testapp.put_json(
        f'/api/matakuliah/{mk_id}',
        {'sks': 4, 'semester': 7},
        status=200,
    )
    assert res_update.json['matakuliah']['sks'] == 4
    assert res_update.json['matakuliah']['semester'] == 7

    testapp.delete(f'/api/matakuliah/{mk_id}', status=200)
    testapp.get(f'/api/matakuliah/{mk_id}', status=404)


"""View root endpoint untuk informasi ringkas RESTful API."""

from pyramid.view import view_config


@view_config(route_name='home', renderer='json')
def home_view(request) -> dict:
    """Mengembalikan status layanan dan daftar endpoint API yang tersedia."""
    return {
        'service': 'Pyramid RESTful API - Manajemen Mahasiswa & Matakuliah',
        'status': 'running',
        'endpoints': {
            'mahasiswa': [
                'GET /api/mahasiswa',
                'GET /api/mahasiswa/{id}',
                'POST /api/mahasiswa',
                'PUT /api/mahasiswa/{id}',
                'DELETE /api/mahasiswa/{id}',
            ],
            'matakuliah': [
                'GET /api/matakuliah',
                'GET /api/matakuliah/{id}',
                'POST /api/matakuliah',
                'PUT /api/matakuliah/{id}',
                'DELETE /api/matakuliah/{id}',
            ],
        },
    }


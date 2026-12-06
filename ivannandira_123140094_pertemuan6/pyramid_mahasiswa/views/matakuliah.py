"""View controller CRUD untuk resource Matakuliah (/api/matakuliah)."""

from pyramid.httpexceptions import HTTPBadRequest, HTTPNotFound
from pyramid.response import Response
from pyramid.view import view_config

from ..models import Matakuliah


def _parse_json_body(request) -> tuple[dict | None, Response | None]:
    """Mem-parsing payload JSON dari body request secara aman."""
    try:
        data = request.json_body
        if not isinstance(data, dict):
            return None, HTTPBadRequest(
                json_body={'error': 'Payload request harus berupa JSON object.'}
            )
        return data, None
    except ValueError:
        return None, HTTPBadRequest(
            json_body={'error': 'Body request harus berformat JSON yang valid.'}
        )


def _parse_id(request) -> int | None:
    """Mengonversi parameter path {id} menjadi integer positif jika valid."""
    try:
        item_id = int(request.matchdict['id'])
        return item_id if item_id > 0 else None
    except (KeyError, ValueError):
        return None


def _is_positive_int(value) -> bool:
    """Memastikan nilai bertipe int (bukan bool) dan lebih besar dari nol."""
    return not isinstance(value, bool) and isinstance(value, int) and value > 0


@view_config(route_name='matakuliah_list', renderer='json')
def matakuliah_list(request) -> dict:
    """Mengembalikan seluruh daftar mata kuliah diurutkan berdasarkan ID menaik."""
    dbsession = request.dbsession
    matakuliahs = dbsession.query(Matakuliah).order_by(Matakuliah.id.asc()).all()
    return {'matakuliah': [mk.to_dict() for mk in matakuliahs]}


@view_config(route_name='matakuliah_detail', renderer='json')
def matakuliah_detail(request):
    """Mengembalikan detail satu mata kuliah berdasarkan ID."""
    mk_id = _parse_id(request)
    if mk_id is None:
        return HTTPBadRequest(json_body={'error': 'ID matakuliah harus berupa angka positif.'})

    matakuliah = request.dbsession.query(Matakuliah).filter_by(id=mk_id).first()
    if matakuliah is None:
        return HTTPNotFound(json_body={'error': 'Matakuliah tidak ditemukan'})

    return {'matakuliah': matakuliah.to_dict()}


@view_config(route_name='matakuliah_add', renderer='json')
def matakuliah_add(request):
    """Menambahkan mata kuliah baru dengan validasi lengkap kode_mk, nama_mk, sks, dan semester."""
    json_data, error_response = _parse_json_body(request)
    if error_response is not None:
        return error_response

    required_fields = ['kode_mk', 'nama_mk', 'sks', 'semester']
    for field in required_fields:
        if field not in json_data or json_data[field] is None:
            return HTTPBadRequest(json_body={'error': f'Field {field} wajib diisi.'})

    for text_field in ['kode_mk', 'nama_mk']:
        val = json_data[text_field]
        if not isinstance(val, str) or not val.strip():
            return HTTPBadRequest(
                json_body={'error': f'Field {text_field} harus berupa teks non-kosong.'}
            )

    if not _is_positive_int(json_data['sks']):
        return HTTPBadRequest(
            json_body={'error': 'Field sks harus berupa bilangan bulat lebih dari 0.'}
        )

    if not _is_positive_int(json_data['semester']):
        return HTTPBadRequest(
            json_body={'error': 'Field semester harus berupa bilangan bulat lebih dari 0.'}
        )

    kode_mk = json_data['kode_mk'].strip().upper()
    dbsession = request.dbsession
    if dbsession.query(Matakuliah).filter_by(kode_mk=kode_mk).first() is not None:
        return HTTPBadRequest(
            json_body={'error': f"Kode mata kuliah '{kode_mk}' sudah terdaftar."}
        )

    matakuliah = Matakuliah(
        kode_mk=kode_mk,
        nama_mk=json_data['nama_mk'].strip(),
        sks=json_data['sks'],
        semester=json_data['semester'],
    )
    dbsession.add(matakuliah)
    dbsession.flush()

    return {'success': True, 'matakuliah': matakuliah.to_dict()}


@view_config(route_name='matakuliah_update', renderer='json')
def matakuliah_update(request):
    """Memperbarui data mata kuliah yang ada berdasarkan ID."""
    mk_id = _parse_id(request)
    if mk_id is None:
        return HTTPBadRequest(json_body={'error': 'ID matakuliah harus berupa angka positif.'})

    dbsession = request.dbsession
    matakuliah = dbsession.query(Matakuliah).filter_by(id=mk_id).first()
    if matakuliah is None:
        return HTTPNotFound(json_body={'error': 'Matakuliah tidak ditemukan'})

    json_data, error_response = _parse_json_body(request)
    if error_response is not None:
        return error_response

    if 'kode_mk' in json_data:
        new_kode = json_data['kode_mk']
        if not isinstance(new_kode, str) or not new_kode.strip():
            return HTTPBadRequest(json_body={'error': 'Field kode_mk tidak boleh kosong.'})
        new_kode = new_kode.strip().upper()
        duplicate = (
            dbsession.query(Matakuliah)
            .filter(Matakuliah.kode_mk == new_kode, Matakuliah.id != mk_id)
            .first()
        )
        if duplicate is not None:
            return HTTPBadRequest(
                json_body={'error': f"Kode mata kuliah '{new_kode}' sudah digunakan."}
            )
        matakuliah.kode_mk = new_kode

    if 'nama_mk' in json_data:
        new_nama = json_data['nama_mk']
        if not isinstance(new_nama, str) or not new_nama.strip():
            return HTTPBadRequest(json_body={'error': 'Field nama_mk tidak boleh kosong.'})
        matakuliah.nama_mk = new_nama.strip()

    if 'sks' in json_data:
        if not _is_positive_int(json_data['sks']):
            return HTTPBadRequest(
                json_body={'error': 'Field sks harus berupa bilangan bulat lebih dari 0.'}
            )
        matakuliah.sks = json_data['sks']

    if 'semester' in json_data:
        if not _is_positive_int(json_data['semester']):
            return HTTPBadRequest(
                json_body={'error': 'Field semester harus berupa bilangan bulat lebih dari 0.'}
            )
        matakuliah.semester = json_data['semester']

    dbsession.flush()
    return {'success': True, 'matakuliah': matakuliah.to_dict()}


@view_config(route_name='matakuliah_delete', renderer='json')
def matakuliah_delete(request):
    """Menghapus data mata kuliah berdasarkan ID."""
    mk_id = _parse_id(request)
    if mk_id is None:
        return HTTPBadRequest(json_body={'error': 'ID matakuliah harus berupa angka positif.'})

    dbsession = request.dbsession
    matakuliah = dbsession.query(Matakuliah).filter_by(id=mk_id).first()
    if matakuliah is None:
        return HTTPNotFound(json_body={'error': 'Matakuliah tidak ditemukan'})

    dbsession.delete(matakuliah)
    dbsession.flush()
    return {
        'success': True,
        'message': f'Matakuliah dengan ID {mk_id} berhasil dihapus.',
    }


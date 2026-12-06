"""View controller CRUD untuk resource Mahasiswa (/api/mahasiswa)."""

import datetime

from pyramid.httpexceptions import HTTPBadRequest, HTTPNotFound
from pyramid.response import Response
from pyramid.view import view_config

from ..models import Mahasiswa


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


@view_config(route_name='mahasiswa_list', renderer='json')
def mahasiswa_list(request) -> dict:
    """Mengembalikan seluruh daftar mahasiswa diurutkan berdasarkan ID menaik."""
    dbsession = request.dbsession
    mahasiswas = dbsession.query(Mahasiswa).order_by(Mahasiswa.id.asc()).all()
    return {'mahasiswas': [m.to_dict() for m in mahasiswas]}


@view_config(route_name='mahasiswa_detail', renderer='json')
def mahasiswa_detail(request):
    """Mengembalikan detail satu mahasiswa berdasarkan ID."""
    mahasiswa_id = _parse_id(request)
    if mahasiswa_id is None:
        return HTTPBadRequest(json_body={'error': 'ID mahasiswa harus berupa angka positif.'})

    mahasiswa = request.dbsession.query(Mahasiswa).filter_by(id=mahasiswa_id).first()
    if mahasiswa is None:
        return HTTPNotFound(json_body={'error': 'Mahasiswa tidak ditemukan'})

    return {'mahasiswa': mahasiswa.to_dict()}


@view_config(route_name='mahasiswa_add', renderer='json')
def mahasiswa_add(request):
    """Menambahkan data mahasiswa baru dengan validasi field wajib dan NIM unik."""
    json_data, error_response = _parse_json_body(request)
    if error_response is not None:
        return error_response

    required_fields = ['nim', 'nama', 'jurusan']
    for field in required_fields:
        value = json_data.get(field)
        if not isinstance(value, str) or not value.strip():
            return HTTPBadRequest(
                json_body={'error': f'Field {field} wajib diisi dan berupa teks non-kosong.'}
            )

    nim = json_data['nim'].strip()
    dbsession = request.dbsession

    if dbsession.query(Mahasiswa).filter_by(nim=nim).first() is not None:
        return HTTPBadRequest(json_body={'error': f"NIM '{nim}' sudah terdaftar."})

    tanggal_lahir = None
    if json_data.get('tanggal_lahir'):
        try:
            tanggal_lahir = datetime.date.fromisoformat(str(json_data['tanggal_lahir']))
        except ValueError:
            return HTTPBadRequest(
                json_body={'error': 'Format tanggal_lahir harus YYYY-MM-DD.'}
            )

    mahasiswa = Mahasiswa(
        nim=nim,
        nama=json_data['nama'].strip(),
        jurusan=json_data['jurusan'].strip(),
        tanggal_lahir=tanggal_lahir,
        alamat=json_data.get('alamat'),
    )
    dbsession.add(mahasiswa)
    dbsession.flush()

    return {'success': True, 'mahasiswa': mahasiswa.to_dict()}


@view_config(route_name='mahasiswa_update', renderer='json')
def mahasiswa_update(request):
    """Memperbarui data mahasiswa yang sudah ada berdasarkan ID."""
    mahasiswa_id = _parse_id(request)
    if mahasiswa_id is None:
        return HTTPBadRequest(json_body={'error': 'ID mahasiswa harus berupa angka positif.'})

    dbsession = request.dbsession
    mahasiswa = dbsession.query(Mahasiswa).filter_by(id=mahasiswa_id).first()
    if mahasiswa is None:
        return HTTPNotFound(json_body={'error': 'Mahasiswa tidak ditemukan'})

    json_data, error_response = _parse_json_body(request)
    if error_response is not None:
        return error_response

    if 'nim' in json_data:
        new_nim = json_data['nim']
        if not isinstance(new_nim, str) or not new_nim.strip():
            return HTTPBadRequest(json_body={'error': 'Field nim tidak boleh kosong.'})
        new_nim = new_nim.strip()
        duplicate = (
            dbsession.query(Mahasiswa)
            .filter(Mahasiswa.nim == new_nim, Mahasiswa.id != mahasiswa_id)
            .first()
        )
        if duplicate is not None:
            return HTTPBadRequest(json_body={'error': f"NIM '{new_nim}' sudah digunakan."})
        mahasiswa.nim = new_nim

    if 'nama' in json_data:
        if not isinstance(json_data['nama'], str) or not json_data['nama'].strip():
            return HTTPBadRequest(json_body={'error': 'Field nama tidak boleh kosong.'})
        mahasiswa.nama = json_data['nama'].strip()

    if 'jurusan' in json_data:
        if not isinstance(json_data['jurusan'], str) or not json_data['jurusan'].strip():
            return HTTPBadRequest(json_body={'error': 'Field jurusan tidak boleh kosong.'})
        mahasiswa.jurusan = json_data['jurusan'].strip()

    if 'alamat' in json_data:
        mahasiswa.alamat = json_data['alamat']

    if 'tanggal_lahir' in json_data:
        if json_data['tanggal_lahir']:
            try:
                mahasiswa.tanggal_lahir = datetime.date.fromisoformat(
                    str(json_data['tanggal_lahir'])
                )
            except ValueError:
                return HTTPBadRequest(
                    json_body={'error': 'Format tanggal_lahir harus YYYY-MM-DD.'}
                )
        else:
            mahasiswa.tanggal_lahir = None

    dbsession.flush()
    return {'success': True, 'mahasiswa': mahasiswa.to_dict()}


@view_config(route_name='mahasiswa_delete', renderer='json')
def mahasiswa_delete(request):
    """Menghapus data mahasiswa berdasarkan ID."""
    mahasiswa_id = _parse_id(request)
    if mahasiswa_id is None:
        return HTTPBadRequest(json_body={'error': 'ID mahasiswa harus berupa angka positif.'})

    dbsession = request.dbsession
    mahasiswa = dbsession.query(Mahasiswa).filter_by(id=mahasiswa_id).first()
    if mahasiswa is None:
        return HTTPNotFound(json_body={'error': 'Mahasiswa tidak ditemukan'})

    dbsession.delete(mahasiswa)
    dbsession.flush()
    return {
        'success': True,
        'message': f'Mahasiswa dengan ID {mahasiswa_id} berhasil dihapus.',
    }


"""Handler JSON untuk rute yang tidak ditemukan (404 Not Found)."""

from pyramid.view import notfound_view_config


@notfound_view_config(renderer='json')
def notfound_view(request) -> dict:
    """Mengembalikan respons JSON terstruktur ketika rute tidak ditemukan."""
    request.response.status = 404
    return {
        'error': 'Endpoint tidak ditemukan.',
        'path': request.path,
    }


"""Handler preflight OPTIONS untuk mendukung permintaan lintas-origin (CORS)."""

from pyramid.response import Response
from pyramid.view import view_config


@view_config(route_name='cors', request_method='OPTIONS')
def cors_options_view(request) -> Response:
    """Mengembalikan respons kosong 200 OK untuk request preflight OPTIONS."""
    return Response(status=200)


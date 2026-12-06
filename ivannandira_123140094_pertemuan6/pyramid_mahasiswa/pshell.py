"""Helper konfigurasi interactive shell Pyramid (pshell)."""

from . import models


def setup(env: dict) -> None:
    """Menyuntikkan dbsession dan modul models ke environment pshell."""
    request = env['request']
    request.tm.begin()
    env['tm'] = request.tm
    env['dbsession'] = request.dbsession
    env['models'] = models


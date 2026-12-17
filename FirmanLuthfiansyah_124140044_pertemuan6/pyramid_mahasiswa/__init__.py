"""Aplikasi RESTful API Manajemen Matakuliah (Pyramid + PostgreSQL)."""
from pyramid.config import Configurator


def main(global_config=None, **settings):
    """Membuat aplikasi WSGI Pyramid."""
    with Configurator(settings=settings) as config:
        config.include('.routes')
        config.include('.models')
        config.scan('.views')
    return config.make_wsgi_app()

"""Peta URL Dispatch.

Predikat request_method membedakan HTTP method pada path yang sama.
"""


def includeme(config):
    """Mendaftarkan lima endpoint Matakuliah."""
    config.add_route(
        'matakuliah_list', '/api/matakuliah', request_method='GET')
    config.add_route(
        'matakuliah_detail', '/api/matakuliah/{id}', request_method='GET')
    config.add_route(
        'matakuliah_add', '/api/matakuliah', request_method='POST')
    config.add_route(
        'matakuliah_update', '/api/matakuliah/{id}', request_method='PUT')
    config.add_route(
        'matakuliah_delete', '/api/matakuliah/{id}',
        request_method='DELETE')

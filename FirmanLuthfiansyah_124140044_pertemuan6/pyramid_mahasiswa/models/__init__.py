"""Registrasi model dan pengaturan koneksi database."""
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from ..config import DATABASE_URL
from .matakuliah import Matakuliah  # registrasi model Matakuliah
from .meta import Base

__all__ = ['Base', 'Matakuliah', 'get_session_factory']


def get_session_factory(url=DATABASE_URL):
    """Membuat session factory yang terhubung ke database."""
    engine = create_engine(url)
    return sessionmaker(bind=engine, expire_on_commit=False)


def includeme(config):
    """Menambahkan request.dbsession ke setiap request Pyramid.

    Session dibuka saat pertama dipakai dan ditutup otomatis setelah
    request selesai. Perubahan data harus di-commit oleh view.
    """
    session_factory = get_session_factory()

    def get_dbsession(request):
        session = session_factory()
        request.add_finished_callback(lambda req: session.close())
        return session

    config.add_request_method(get_dbsession, 'dbsession', reify=True)

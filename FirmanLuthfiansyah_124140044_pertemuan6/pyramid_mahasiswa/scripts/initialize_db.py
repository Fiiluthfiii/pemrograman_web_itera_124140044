"""Seeding data awal matakuliah.

Cara pakai (dari folder proyek, setelah migrasi):
    python -m pyramid_mahasiswa.scripts.initialize_db

Aman dijalankan berulang kali: kode_mk yang sudah ada dilewati.
"""
from sqlalchemy.exc import SQLAlchemyError

from ..models import Matakuliah, get_session_factory

DATA_AWAL = [
    {'kode_mk': 'IF2110', 'nama_mk': 'Pemrograman Web',
     'sks': 3, 'semester': 3},
    {'kode_mk': 'IF3140', 'nama_mk': 'Basis Data',
     'sks': 4, 'semester': 5},
    {'kode_mk': 'IF2120', 'nama_mk': 'Struktur Data',
     'sks': 3, 'semester': 3},
    {'kode_mk': 'IF3130', 'nama_mk': 'Jaringan Komputer',
     'sks': 3, 'semester': 5},
]


def main():
    """Menambahkan data awal yang belum ada ke tabel matakuliah."""
    session = get_session_factory()()
    try:
        jumlah = 0
        for data in DATA_AWAL:
            ada = session.query(Matakuliah).filter_by(
                kode_mk=data['kode_mk']).first()
            if ada is None:
                session.add(Matakuliah(**data))
                jumlah += 1
        session.commit()
        print(f'Seeding matakuliah: {jumlah} data ditambahkan')
    except SQLAlchemyError as error:
        session.rollback()
        print('Seeding gagal. Cek config.py dan pastikan sudah menjalankan:')
        print('  python -m alembic upgrade head')
        print(f'Detail: {error.__class__.__name__}')
    finally:
        session.close()


if __name__ == '__main__':
    main()

"""Konfigurasi aplikasi.

Ubah user, password, dan nama database sesuai PostgreSQL di komputermu.
Format: postgresql+pg8000://USER:PASSWORD@HOST:PORT/NAMA_DATABASE
"""
import os

DATABASE_URL = os.environ.get(
    'DATABASE_URL',
    'postgresql+pg8000://pyramid_user:pyramid_pass@localhost:5432/'
    'pyramid_mahasiswa',
)

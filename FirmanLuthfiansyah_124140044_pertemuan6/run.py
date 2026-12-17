"""Menjalankan aplikasi dengan server Waitress.

Cara pakai: python run.py
"""
from waitress import serve

from pyramid_mahasiswa import main

if __name__ == '__main__':
    app = main()
    print('Server berjalan di http://localhost:6543 (tekan Ctrl+C berhenti)')
    serve(app, host='127.0.0.1', port=6543)

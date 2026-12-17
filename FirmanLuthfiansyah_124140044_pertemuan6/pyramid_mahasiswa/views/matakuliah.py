"""View controller CRUD untuk Manajemen Matakuliah.

Status HTTP yang dipakai: 200 (sukses), 400 (data tidak valid),
dan 404 (data tidak ditemukan).
"""
from pyramid.view import view_config
from sqlalchemy.exc import IntegrityError

from ..models import Matakuliah

FIELD_WAJIB = ('kode_mk', 'nama_mk', 'sks', 'semester')
MAX_INT = 2147483647  # batas tipe INTEGER di PostgreSQL


def _error(request, status, pesan):
    """Respons error JSON dengan status HTTP tertentu."""
    request.response.status_int = status
    return {'error': pesan}


def _tidak_ditemukan(request):
    return _error(
        request, 404,
        f"Matakuliah dengan ID {request.matchdict['id']} tidak ditemukan")


def _ambil_json(request):
    """Membaca body JSON. Mengembalikan (data, pesan_error)."""
    try:
        data = request.json_body
    except ValueError:
        return None, 'Body request harus berupa JSON yang valid'
    if not isinstance(data, dict):
        return None, 'Body request harus berupa objek JSON'
    return data, None


def _bilangan_positif(nilai):
    """True jika nilai integer lebih dari 0 (True/False tidak dihitung)."""
    return (isinstance(nilai, int) and not isinstance(nilai, bool)
            and 0 < nilai <= MAX_INT)


def _validasi(data, lengkap):
    """Memvalidasi data. Mengembalikan (data_bersih, pesan_error).

    lengkap=True (POST): semua field wajib ada.
    lengkap=False (PUT): hanya field yang dikirim yang diperiksa.
    """
    if lengkap:
        for field in FIELD_WAJIB:
            if data.get(field) in (None, ''):
                return None, f'Field {field} wajib diisi!'

    bersih = {}
    for field in ('kode_mk', 'nama_mk'):
        if field in data:
            nilai = data[field]
            if not isinstance(nilai, str) or not nilai.strip():
                return None, f'Field {field} harus berupa teks tidak kosong'
            bersih[field] = nilai.strip()
    for field in ('sks', 'semester'):
        if field in data:
            if not _bilangan_positif(data[field]):
                return None, (f'Field {field} harus berupa bilangan bulat '
                              'lebih dari 0')
            bersih[field] = data[field]
    return bersih, None


def _cari(request):
    """Mengambil Matakuliah berdasarkan {id}; None jika tidak ada."""
    try:
        mk_id = int(request.matchdict['id'])
    except ValueError:
        return None
    if not 0 < mk_id <= MAX_INT:
        return None
    return request.dbsession.get(Matakuliah, mk_id)


def _commit(request):
    """Menyimpan perubahan. Mengembalikan respons error jika gagal."""
    try:
        request.dbsession.commit()
    except IntegrityError:
        request.dbsession.rollback()
        return _error(request, 400, 'Kode mata kuliah sudah terdaftar')
    return None


@view_config(route_name='matakuliah_list', renderer='json')
def matakuliah_list(request):
    """GET /api/matakuliah: seluruh daftar mata kuliah."""
    daftar = request.dbsession.query(Matakuliah).order_by(
        Matakuliah.id).all()
    return {'matakuliahs': [mk.to_dict() for mk in daftar]}


@view_config(route_name='matakuliah_detail', renderer='json')
def matakuliah_detail(request):
    """GET /api/matakuliah/{id}: detail satu mata kuliah (404 jika kosong)."""
    mk = _cari(request)
    if mk is None:
        return _tidak_ditemukan(request)
    return {'matakuliah': mk.to_dict()}


@view_config(route_name='matakuliah_add', renderer='json')
def matakuliah_add(request):
    """POST /api/matakuliah: tambah data (400 jika tidak lengkap/valid)."""
    data, pesan = _ambil_json(request)
    if pesan:
        return _error(request, 400, pesan)
    bersih, pesan = _validasi(data, lengkap=True)
    if pesan:
        return _error(request, 400, pesan)

    mk = Matakuliah(**bersih)
    request.dbsession.add(mk)
    gagal = _commit(request)
    if gagal:
        return gagal
    return {'success': True, 'matakuliah': mk.to_dict()}


@view_config(route_name='matakuliah_update', renderer='json')
def matakuliah_update(request):
    """PUT /api/matakuliah/{id}: ubah data (field yang dikirim saja)."""
    mk = _cari(request)
    if mk is None:
        return _tidak_ditemukan(request)

    data, pesan = _ambil_json(request)
    if pesan:
        return _error(request, 400, pesan)
    bersih, pesan = _validasi(data, lengkap=False)
    if pesan:
        return _error(request, 400, pesan)
    if not bersih:
        return _error(
            request, 400,
            'Kirim minimal satu field: kode_mk, nama_mk, sks, semester')

    for field, nilai in bersih.items():
        setattr(mk, field, nilai)
    gagal = _commit(request)
    if gagal:
        return gagal
    return {'success': True, 'matakuliah': mk.to_dict()}


@view_config(route_name='matakuliah_delete', renderer='json')
def matakuliah_delete(request):
    """DELETE /api/matakuliah/{id}: hapus data (404 jika tidak ada)."""
    mk = _cari(request)
    if mk is None:
        return _tidak_ditemukan(request)

    mk_id = mk.id
    request.dbsession.delete(mk)
    request.dbsession.commit()
    return {
        'success': True,
        'message': f'Matakuliah dengan ID {mk_id} berhasil dihapus',
    }

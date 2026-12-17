from library_api.models.category import Category
from library_api.models.book import Book


def test_category_book_relationship(dbsession):
    """Model: relasi Category ke Book bekerja dua arah."""
    category = Category(name='Teknologi Test')
    dbsession.add(category)
    dbsession.flush()

    book = Book(title='Buku Test', author='Penulis', isbn='TEST-001',
                price=10.5, stock=1, category_id=category.id)
    dbsession.add(book)
    dbsession.flush()

    assert book.id is not None
    assert book.created_at is not None
    assert book.category.name == 'Teknologi Test'
    assert category.books[0].isbn == 'TEST-001'


def test_get_categories_endpoint(testapp):
    """Endpoint 1: GET /api/v1/categories."""
    res = testapp.get('/api/v1/categories', status=200)
    assert isinstance(res.json, list)


def test_create_category_endpoint(testapp):
    """Endpoint 2: POST /api/v1/categories dengan data valid."""
    res = testapp.post_json(
        '/api/v1/categories',
        {'name': 'Kategori Baru', 'description': 'Contoh'},
        status=201,
    )
    assert res.json['name'] == 'Kategori Baru'
    assert 'id' in res.json


def test_create_category_invalid(testapp):
    """Endpoint 2: POST tanpa name harus ditolak validasi."""
    res = testapp.post_json(
        '/api/v1/categories',
        {'description': 'tanpa nama'},
        status=400,
    )
    assert 'name' in res.json['errors']
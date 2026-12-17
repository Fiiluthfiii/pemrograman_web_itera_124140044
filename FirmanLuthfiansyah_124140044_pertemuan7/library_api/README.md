# LibraryAPI - Pertemuan 7 PAW

**Nama:** Firman Luthfiansyah
**NIM:** 124140044
**Kelas:** RA

## Deskripsi
REST API perpustakaan menggunakan Pyramid, SQLAlchemy, Alembic, Marshmallow, dan PostgreSQL.

## Relasi Model
- `Category` (1) ke `Book` (banyak). Kolom `books.category_id` adalah foreign key ke `categories.id`.
- Kategori yang masih memiliki buku tidak dapat dihapus.

## Instalasi
Jalankan dari folder `library_api`:

```bash
py -3.12 -m venv ..\venv
..\venv\Scripts\activate
python -m pip install -e ".[testing]"
python -m pip install "sqlalchemy>=2.0.31" "psycopg2-binary>=2.9.10" python-dotenv "marshmallow>=3.19.0,<4.0.0"
```

## Konfigurasi `.env`
Buat file `.env` di folder `library_api` (sejajar `development.ini`):

```ini
DB_USER=postgres
DB_PASSWORD=isi_password_anda
DB_HOST=localhost
DB_PORT=5432
DB_NAME=library_api_db
```

Buat database `library_api_db` di PostgreSQL terlebih dahulu.

## Migrasi dan Seeding

```bash
python -m alembic -c development.ini upgrade head
python -m library_api.scripts.initialize_db
```

## Menjalankan Server

```bash
python -m pyramid.scripts.pserve development.ini
```

Server berjalan di `http://localhost:6543`.

## Endpoint

| Method | Endpoint | Fungsi |
|---|---|---|
| GET, POST | `/api/v1/categories` | Daftar atau tambah kategori |
| GET, PUT, DELETE | `/api/v1/categories/{id}` | Detail, ubah, atau hapus kategori |
| GET, POST | `/api/v1/books` | Daftar atau tambah buku |
| GET, PUT, DELETE | `/api/v1/books/{id}` | Detail, ubah, atau hapus buku |

## Menjalankan Test

```bash
python -m pytest tests/test_library.py -v
```

## Hasil Pengujian

### 1. Unit test (pytest)
![pytest](screenshots/01-pytest.png)

### 2. GET daftar kategori
![GET categories](screenshots/02-get-categories.png)

### 3. GET daftar buku (dengan objek category)
![GET books](screenshots/03-get-books.png)

### 4. POST kategori baru
![POST category](screenshots/04-post-category.png)

### 5. POST buku baru
![POST book](screenshots/05-post-book.png)

### 6. PUT update buku
![PUT book](screenshots/06-put-book.png)

### 7. Validasi, aturan bisnis, dan DELETE buku
![Validasi dan DELETE](screenshots/07-validasi-dan-delete.png)

### 8. GET buku setelah DELETE
![GET books after delete](screenshots/08-get-books-after-delete.png)